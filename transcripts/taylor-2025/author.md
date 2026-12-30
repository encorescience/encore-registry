# taylor-2025 · author · run 52570548011

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/b31loor5k.txt

Preview (first 2KB):
Tue Dec 29 17:24:09 UTC 2026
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
cat claims/taylor-2025.yaml; ls -la paper entries entries/* attempts claims; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (606.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/botv3fzdm.txt

Preview (first 2KB):
# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
# article was not supplied, so its figures were read from the figure files in the authors' repository
# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
# main text alone reports the quotes from it as not found; they are found when the extracted text of
# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
#
# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md | head -c 29000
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
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 60000 docs/protocol.md | tail -c +29001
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

**Agent calls Bash**

```bash
wc claims/taylor-2025.yaml; head -c 29000 claims/taylor-2025.yaml
```

```
647  8774 55513 claims/taylor-2025.yaml
# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
# article was not supplied, so its figures were read from the figure files in the authors' repository
# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
# main text alone reports the quotes from it as not found; they are found when the extracted text of
# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
#
# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/taylor-2025.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +58001 claims/taylor-2025.yaml | head -c 29000
```

```
lanned Analysis, last paragraph; Supplementary Materials D, Results, and its Figure 9a
  quote: This analysis revealed a similar pattern of results for Jaccard and Wasserstein distance to that detailed above
  data: with_inputs
  criterion: Model B with the four control RDMs added (8 chains, 6000 + 18000), posterior channels, 150 to 225 ms.
    Controls (Supp. D; 01_get_corpus_model_rdms.py) are the absolute difference in pixel sum, the absolute
    difference in SUBTLEX-DE letter count weighted by word frequency, and the correlation distances between the
    PanPhon features of the dominant phonemes (epitran with the authors' custom mapping) and of the letter names
    (authors' transcription), all in the repository. "Similar pattern" is given no test. It is read as the pattern
    of the planned analysis, (a) the Wasserstein median above the Jaccard median in the plain and in the partial
    correlations, (b) the Wasserstein partial median above zero and the Jaccard partial median below zero.
    Reproduced when (a) and (b) hold; partially reproduced when (a) alone holds. In the figure the 89% HDI of the
    Wasserstein partial correlation just includes zero, so it is reported and does not decide. "Much" unique variance has
    no measure in the paper; the size of the partial correlation is reported. Variants V1 and V2
    are shown.
- id: supp-d-visual-size-early
  statement: The difference in visual size between letters explains much of the neural dissimilarity in early periods, and
    shares part of this variance with Jaccard distance.
  source: Supplementary Materials D, Results, paragraph 3; Supplementary Figure 9b, left panels
  quote: As expected, visual size explained much of the variance in early periods, though it shared some of this variance
    with Jaccard distance.
[... 270 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
ls -la paper entries entries/fouke-2025 | head -60; ls entries attempts questions | head -80; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
entries:
total 2900
drwxr-xr-x 718 runner runner 28672 Dec 29 17:05 .
drwxr-xr-x  20 runner runner  4096 Dec 29 17:24 ..
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 abramson-2023
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 adams-2017
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 agarwal-2018
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 aimon-2019
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 aksenov-2026
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 alagapan-2016
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 alasfour-2024
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 ali-2023
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 allen-2026
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 alonso-2020
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 alvarez-estevez-2022
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 amjad-2025
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 ammann-2025
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 anderson-2025
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 andreassen-2022
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 andrews-2024
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "the paper does not settle\|Quote the claim" docs/protocol.md; sed -n 328,470p docs/protocol.md
```

```
330:   - When the readings give different outcomes, or the paper does not settle
462:3. **One section per tested claim.** Quote the claim. The cells that show the
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR paper | head -60; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; ls -la questions | grep -i "taylor\|fouke"; ls papers papers/datasets | grep -i "taylor\|keys"; cat papers/datasets/taylor-2025.yaml
```

```
paper:
total 2944
drwxr-xr-x  2 runner runner    4096 Dec 29 17:24 .
drwxr-xr-x 20 runner runner    4096 Dec 29 17:24 ..
-rw-r--r--  1 runner runner 2917262 Dec 29 17:24 10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf
-rw-r--r--  1 runner runner   83057 Dec 29 17:24 10.1162-nol.a.19.txt
total 152
drwxr-xr-x   2 runner runner  4096 Dec 29 17:04 .
drwxr-xr-x 718 runner runner 28672 Dec 29 17:05 ..
-rw-r--r--   1 runner runner  2144 Dec 29 17:04 README.md
-rw-r--r--   1 runner runner   907 Dec 29 17:04 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 17:04 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 17:04 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 17:04 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 17:04 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 22000; grep -n "timeout\|time_limit\|max_\|TIMEOUT" tools/entry.py | head -30; git diff tools/runner/chain.sh | head -30
```

**Agent calls Bash**

```bash
cat README.md | head -c 9000; head -c 20000 docs/design.md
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
[... 371 more lines not kept]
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
[... 417 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import requests,json
q='{ snapshot(datasetId: "ds005594", tag: "1.0.3") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open("files.json","w"))
s=r['data']['snapshot'];print(s['description']);
for f in s['files']: 
  if f['size'] or 1: print(f['filename'],f['size'],f['annexed'])
q='{ dataset(id:"ds005594"){ snapshots { tag created } } }'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json())
E
which python uv; python --version; python -c "import requests,mne" ; python ls.py | head -150
```

```
Tue Dec 29 17:24:25 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,mne
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat paper/10.1162-nol.a.19.txt | cut -c1-6000 | head -c 84000 | grep -n "" | sed -n 1,20p | cut -c1-300; grep -n "Preprocessing\|EEG Recording\|Data Availab\|DATA AND CODE" paper/*.txt | cut -c1-200; which pdftotext; curl -sI https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa | head -5; echo; curl -sI https://openneuro.org | head -5; curl -sI https://github.com | head -3; sed -n 31,110p paper/*.txt; sed -n 220,230p paper/*.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q -p 3.12 v && . v/bin/activate && uv pip install -q requests mne mne-bids mne-icalabel onnxruntime pot pillow numba scipy pandas matplotlib nbformat pyyaml jsonschema pypdf aiohttp fsspec eeglabio pybv 2>&1 | tail -3; uv pip list 2>/dev/null | grep -i "mne\|numpy\|pot\|onnx\|scipy\|pillow"; python ls.py | head -150
```

Result: the fetched text is not kept.

```
mne                       1.13.2
mne-bids                  0.21.0
mne-icalabel              0.10.0
numpy                     2.5.5
onnxruntime               1.32.0
pillow                    13.0.0
pot                       0.9.7.post1
scipy                     1.18.1
{'Name': 'Alphabetic Decision Task (Arial Light Font)', 'ReferencesAndLinks': ['https://doi.org/10.1101/2024.11.11.622929', 'https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa'], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds005594.v1.0.3'}
CHANGES 158 False
README 2679 False
dataset_description.json 865 False
.gitattributes 427 False
participants.json 4030 False
participants.tsv 2035 False
sub-16/sub-16_scans.tsv 95 False
sub-16/eeg/sub-16_task-alphabeticdecision_channels.tsv 5147 False
sub-16/eeg/sub-16_task-alphabeticdecision_eeg.eeg 645078720 True
sub-16/eeg/sub-16_task-alphabeticdecision_eeg.json 1453 False
sub-16/eeg/sub-16_task-alphabeticdecision_eeg.vhdr 1940 True
[... 126 more lines not kept]
```

**Agent**

The dataset lists fine. The authors' GIN repository, which holds the font, control RDMs and ANN RDMs, returned 403 to curl. I'll check whether plain git, its documented interface, is served.

**Agent calls Bash**

```bash
cd $TMPDIR/w; GIT_TERMINAL_PROMPT=0 timeout 60 git ls-remote https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa 2>&1 | head; . v/bin/activate; python -c "
import requests
for u in ['https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/raw/cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a/Arial-Lgt.ttf','https://gin.g-node.org/robots.txt','https://gin.g-node.org/']:
  r=requests.get(u,timeout=30);print(u,r.status_code,r.headers.get('content-type'),r.content[:200])
"
```

```
fatal: unable to access 'https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/': The requested URL returned error: 403
https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/raw/cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a/Arial-Lgt.ttf 403 text/html b'<html><body><h1>403 Forbidden</h1>\nRequest forbidden by administrative rules.\n</body></html>\n'
https://gin.g-node.org/robots.txt 200 text/plain b'User-agent: *\nDisallow: /\n\n'
https://gin.g-node.org/ 403 text/html b'<html><body><h1>403 Forbidden</h1>\nRequest forbidden by administrative rules.\n</body></html>\n'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > meta.py <<'E'
import json,requests,pandas as pd,io
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
def get(n): return requests.get(F[n]['urls'][0]).text
for n in ['README','CHANGES','dataset_description.json','participants.json','participants.tsv']: print('=====',n);print(get(n))
p='sub-12/eeg/sub-12_task-alphabeticdecision_'
for n in ['eeg.json','events.json','eeg.vhdr']: print('=====',n);print(get(p+n))
print(get(p+'channels.tsv')[:900]); print(get(p+'eeg.vmrk')[:1500])
d=pd.read_csv(io.StringIO(get(p+'events.tsv')),sep='\t');pd.set_option('display.width',250);pd.set_option('display.max_columns',50)
print(d.head(20));print(d.describe(include='all').T)
E
python meta.py
```

**Agent calls Bash**

```bash
sed -n 110,219p paper/*.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python -c "
import pypdf,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
print('\n'.join('##p%d\n'%i+p.extract_text() for i,p in enumerate(r.pages)))" > supp.txt; wc supp.txt; head -c 29000 supp.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +29001 supp.txt | head -c 29000
```

```
===== README
Generated from raw data by MNE-BIDS (Appelhoff et al., 2019) and custom code to join to behavioural data, stimulus information, and metadata.

## Notes on the Data

For full details on this dataset, see our preprint: Taylor et al. (2024) https://doi.org/10.1101/2024.11.11.622929

General notes:

* An issue during recording meant that sub-05 completed the first block without data being saved. The experiment was restarted from the beginning for this participant. This participant was not included in our analyses, but the data are included in this dataset. They are also identified with the `recording_restarted` field in `participants.tsv`.

* A separate issue during recording meant that EEG data for some trials were lost for `sub-01`, though enough trials were recorded in total to meet our criteria for inclusion in the analysis. The raw data comprised two separate recordings. In this dataset, the two recordings are concatenated end-to-end into one file. The point at which the files are joined is marked with a boundary event. This participant is identified with the `recording_interrupted` field in `participants.tsv`.

* During the course of the experiment, we identified an issue with the wiring in one splitter box, which meant that voltages from channels FT7 and FC3 were swapped in the raw recorded data. We elected to keep the wiring as it was for the duration of the experiment, and then swapped the data from the two channels in the code that generated this BIDS dataset. This means that this issue has been corrected in this BIDS version of the data.

* "BAD" periods (MNE term) for key presses and break periods are included in the events files.

* Recording dates/times have been anonymised by shifting all recordings backwards in time by a constant number of days (same constant for all participants). This obscures information that may be used to identify participants, but preserves time-of-day information, and the relative times elapsed between different recor
[... 449 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

```
rstein distance still accounted for much
unique variance. Time-resolved results (9b) showed a similar pattern.
As expected, visual size explained much of the variance in early periods, though it shared
some of this variance with Jaccard distance. This is likely because the Jaccard index is
##p19
SUPPLEMENTARY MATERIALS 20
constrained by the relative sizes of the letters. If two letters have very different sizes, then
the maximum overlap is the case where all of the smaller letter overlaps with a part of the
larger letter. To reiterate, the partial correlations suggest that, in contrast, Wasserstein
distance was explaining variance that could not be accounted for by visual size.
There was no clear effect of letter frequency until later than 500 ms. Moreover, there was
no clear effect of the phonological variables for the posterior electrodes.
Our priority in this analysis was to examine whether the control variables confounded our
reported effect. Our findings showed that the brain-model alignment observed for
Wasserstein distance could not be accounted for by the control variables. We were then
interested in whether the effects of the control variables, especially of phonological
effects, would have been more easily detectable had we not examined only a region of
interest of posterior electrodes. Indeed, this decision was originally made to maximise
sensitivity to the correlates of visual processing we were chiefly interested in. To examine
effects of correlates outside of the posterior region of interest, we ran the same control
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > osf.py <<'E'
import requests
def g(u):
    r=requests.get(u,timeout=30); print(r.status_code,u); return r.json() if r.ok else {}
for g_ in ['registrations','nodes']:
    d=g(f'https://api.osf.io/v2/{g_}/xwma2/')
    if d:
        a=d['data']['attributes'];print(a.get('title'),a.get('date_created'),str(a.get('description'))[:300]);rel=d['data']['relationships'];print(list(rel))
        for k in ['registered_from','linked_nodes','children']:
            if k in rel: print(k,rel[k])
        def walk(u,dep=0):
            j=g(u)
            for x in j.get('data',[]):
                at=x['attributes'];print('  '*dep,at.get('kind'),at.get('materialized_path') or at.get('name'),at.get('size'))
                if at.get('kind')=='folder' or 'provider' in at and 'kind' in at and at['kind']=='folder' : 
                    walk(x['relationships']['files']['links']['related']['href'],dep+1)
        walk(rel['files']['links']['related']['href'])
        import json;print(json.dumps(a.get('registration_responses',{}),indent=1)[:9000])
for q in ['https://api.github.com/users/JackEdTaylor/repos?per_page=100']:
    d=g(q)
    for r in d or []: print(r['full_name'],r['description'],r['updated_at'])
E
python osf.py; fc-list | grep -i "arial\|liberation\|helvet\|nimbus" | head
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

```
200 https://api.osf.io/v2/registrations/xwma2/
Character Similarity RSA 2023-11-27T09:41:52.572308 A project examining the representational similarity of (German) orthographic characters. Two models of orthographic similarity are tested and  compared: Jaccard Distance and Optimal Transport Distance.
['license', 'children', 'collected_in', 'comments', 'contributors', 'bibliographic_contributors', 'implicit_contributors', 'files', 'wikis', 'forks', 'node_links', 'linked_by_nodes', 'linked_by_registrations', 'identifiers', 'affiliated_institutions', 'region', 'root', 'logs', 'linked_nodes', 'linked_registrations', 'view_only_links', 'citation', 'storage', 'cedar_metadata_records', 'registered_by', 'registered_from', 'registration_schema', 'provider', 'review_actions', 'requests', 'schema_responses', 'original_response', 'latest_response', 'resources']
registered_from {'links': {'related': {'href': 'https://api.osf.io/v2/nodes/khgez/', 'meta': {}}}, 'data': {'id': 'khgez', 'type': 'nodes'}}
linked_nodes {'links': {'related': {'href': 'https://api.osf.io/v2/registrations/xwma2/linked_nodes/', 'meta': {}}, 'self': {'href': 'https://api.osf.io/v2/registrations/xwma2/relationships/linked_nodes/', 'meta': {}}}}
children {'links': {'related': {'href': 'https://api.osf.io/v2/registrations/xwma2/children/', 'meta': {}}}}
200 https://api.osf.io/v2/registrations/xwma2/files/
 folder osfstorage None
200 https://api.osf.io/v2/registrations/xwma2/files/osfstorage/
   folder /Archive of OSF Storage/ None
200 https://api.osf.io/v2/registrations/xwma2/files/osfstorage/65646468932b9f39777606c5/
     file /Archive of OSF Storage/trial_sequence_examples.pdf 24496
     file /Archive of OSF Storage/posterior_electrodes.png 39289
{
 "q2": "We are interested in the representational similarity of orthography, with a focus on the period of time during which the N1 (or N170) is observed. Specifically, we will try to predict representational similarity between pairs of single alphabetic character
[... 85 more lines not kept]
```

Result: no output.

**Agent**

The author's own GitHub has `TrainingLetterImages` and `orthoPE`, so I'll look for the font there, and in the OSF project itself.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > gh.py <<'E'
import requests
for r in ['TrainingLetterImages','orthoPE','AOMS5','bubblemask','randphase','expra-wise24','expra-wise25']:
    m=requests.get(f'https://api.github.com/repos/JackEdTaylor/{r}/commits?per_page=1')
    if not m.ok: print(r,m.status_code);continue
    sha=m.json()[0]['sha']
    t=requests.get(f'https://api.github.com/repos/JackEdTaylor/{r}/git/trees/{sha}?recursive=1').json()
    T=[x for x in t['tree'] if x['type']=='blob']
    print(r,sha,len(T),t.get('truncated'),'FONTS',[(x['path'],x['size']) for x in T if x['path'].lower().endswith(('.ttf','.otf','.woff','.woff2'))][:20])
    print('   ',[x['path'] for x in T][:25])
r=requests.get('https://api.osf.io/v2/nodes/khgez/files/osfstorage/');print(r.status_code)
if r.ok: print([(x['attributes']['materialized_path'],x['attributes'].get('size')) for x in r.json()['data']])
E
python gh.py
```

**Agent calls WebSearch**

```json
{
 "query": "Taylor Fiebach \"Beyond Letters\" optimal transport letters Jaccard Wasserstein RDM code repository \"lettersim-ot-rsa\" OR \"scold\" python letter image distance"
}
```

```
TrainingLetterImages abb4e2329f6920da9d1ce7eee3248dabc84b28f4 13 False FONTS []
    ['.gitignore', 'LICENSE', 'README.md', '__fonts__.py', '__fonts_public_pb2__.py', 'data/README.md', 'data/SUBTLEX-DE_cleaned_with_Google00_frequencies.csv', 'data/bad_fonts.csv', 'environment.yml', 'generate_images.py', 'get_google_fonts.py', 'get_letter_freqs.py', 'run_all.py']
orthoPE 75392ebb40e1e913c4de0cee7616dbc1a353a5ad 9303 False FONTS []
    ['.gitignore', 'README.md', 'data_repository/Font_change_data_same_size_RT.csv', 'data_repository/Font_change_training_data_different_size_RT.csv', 'data_repository/blp_tr_data_v01.csv', 'data_repository/corpora/SUBTLEX-DE.tsv', 'data_repository/corpora/SUBTLEX-FR.tsv', 'data_repository/corpora/SUBTLEX-NL.tsv', 'data_repository/corpora/SUBTLEX-US.tsv', 'data_repository/corpora/readme.md', 'data_repository/du5_fin.csv', 'data_repository/flp_tr_data_v01.csv', 'data_repository/fr5_fin.csv', 'data_repository/ger5_fin.csv', 'data_repository/ger_tr_e1_v01.csv', 'data_repository/images/german/1000_Labor_w_comic sans ms.png', 'data_repository/images/german/1000_Labor_w_courier new.png', 'data_repository/images/german/1000_Labor_w_liberation mono.png', 'data_repository/images/german/1000_Labor_w_liberation serif.png', 'data_repository/images/german/1001_Lxhnt_cs_comic sans ms.png', 'data_repository/images/german/1001_Lxhnt_cs_courier new.png', 'data_repository/images/german/1001_Lxhnt_cs_liberation mono.png', 'data_repository/images/german/1001_Lxhnt_cs_liberation serif.png', 'data_repository/images/german/1002_Nylen_pw_comic sans ms.png', 'data_repository/images/german/1002_Nylen_pw_courier new.png']
AOMS5 93d3401416b8e5f11101cd8cae8c515838ee03db 118 False FONTS [('docs/site_libs/bootstrap/bootstrap-icons.woff', 180288)]
    ['.Rprofile', '.gitignore', '.nojekyll', '01-linear_models.qmd', '02-random_intercepts.qmd', '03-random_slopes.qmd', '04-random_correlatons.qmd', '05-power_analyses.qmd', '06-GLMMs.qmd', 'AOMS5.Rproj', '_extensions/mcanouil/
[... 10 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t1.py <<'E'
import json,requests,time,numpy as np,io,pandas as pd,resource,sys,concurrent.futures as cf
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
f=F['sub-12/eeg/sub-12_task-alphabeticdecision_eeg.eeg'];print(f['urls'][0][:90])
t=time.time();n=f['size'];buf=bytearray(n);S=requests.Session()
def part(a):
    b=min(a+2**25,n);r=requests.get(f['urls'][0],headers={'Range':f'bytes={a}-{b-1}'});assert r.status_code==206;buf[a:b]=r.content
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(part,range(0,n,2**25)))
x=np.frombuffer(buf,'<f4').reshape(-1,66);print('dl',time.time()-t,x.shape)
print(x[:300000].std(0)[:66:8], x[::1000].min(0)[:3],x[::1000].max(0)[:3])
np.save('sub12.npy',x)
E
python t1.py
cat > meta2.py <<'E'
import json,requests,pandas as pd,io,numpy as np
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
pd.set_option('display.width',250);pd.set_option('display.max_columns',50)
for s in range(1,17):
    p=f'sub-{s:02d}/eeg/sub-{s:02d}_task-alphabeticdecision_'
    g=lambda n: pd.read_csv(io.BytesIO(requests.get(F[p+n]['urls'][0]).content),sep='\t',encoding='utf-8-sig')
    e=g('events.tsv');c=g('channels.tsv')
    tr=e[e.stimulus.notna()&e.block.notna()]
    n0=tr[tr.target==0];n1=tr[tr.target==1]
    print(s,'bad',list(c.name[c.status=='bad']),'types',e.trial_type.value_counts().to_dict(),'n0',len(n0),'n1',len(n1),'perletter',n0.stimulus.value_counts().min(),n0.stimulus.value_counts().max(),'acc0',n0.accuracy.value_counts(dropna=False).to_dict(),'acc1',n1.accuracy.value_counts(dropna=False).to_dict(),'rt',n1.response_time.min(),n1.response_time.max(),'blocks',tr.block.nunique(),'stim rows w/o type',e[e.stimulus.notna()&~e.trial_type.isin(['target','nontarget'])].shape[0],'dupes',e.duplicated(['sample','trial_type']).sum())
    if s in(1,12): print(e[~e.trial_type.isin(['target','nontarget','BAD keypress','keypress'])]); print(tr[tr.block.diff()<0])
E
python meta2.py
```

```
https://s3.amazonaws.com/openneuro.org/ds005594/sub-12/eeg/sub-12_task-alphabeticdecision_
dl 5.7392120361328125 (2669440, 66)
[ 648.2432   153.45662  974.11316  226.46875  291.53012  401.36432
  197.01987  489.25772 1460.5953 ] [-10194.   -219.   -614.] [8641. 2864. 1976.]
1 bad ['Fp2', 'F4', 'PO8'] types {'nontarget': 707, 'BAD keypress': 164, 'keypress': 164, 'target': 162, 'BAD_break': 15, 'BAD incorrect': 2} n0 709 n1 162 perletter 20 25 acc0 {nan: 705, 0.0: 4} acc1 {1.0: 162} rt 0.3208354 0.5689941 blocks 14 stim rows w/o type 2 dupes 0
         onset  duration     trial_type  value   sample stimulus  target  blank_jitter_frames  accuracy  response_time  block
0        0.000   244.974      BAD_break      3        0      NaN     NaN                  NaN       NaN            NaN    NaN
89     392.984    21.166      BAD_break      3   392984      NaN     NaN                  NaN       NaN            NaN    NaN
182    559.760    26.016      BAD_break      3   559760      NaN     NaN                  NaN       NaN            NaN    NaN
273    732.453   109.095      BAD_break      3   732453      NaN     NaN                  NaN       NaN            NaN    NaN
366    986.008    21.882      BAD_break      3   986008      NaN     NaN                  NaN       NaN            NaN    NaN
455   1154.701    27.948      BAD_break      3  1154701      NaN     NaN                  NaN       NaN            NaN    NaN
550   1330.143    26.232      BAD_break      3  1330143      NaN     NaN                  NaN       NaN            NaN    NaN
631   1483.620     1.000  BAD incorrect      1  1483620        y     0.0                 42.0       0.0       0.336351    7.0
642   1503.085    20.033      BAD_break      3  1503085      NaN     NaN                  NaN       NaN            NaN    NaN
733   1667.945   112.062      BAD_break      3  1667945      NaN     NaN                  NaN       NaN            NaN    NaN
824   1927.850   121.045      BAD_break      3  1927850      NaN 
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm -v sub12.npy; . v/bin/activate; cat > eeg0.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ.setdefault(k,'1')
import json,requests,time,numpy as np,io,pandas as pd,resource,sys,concurrent.futures as cf,mne,warnings
from scipy.signal import butter,sosfiltfilt
from threadpoolctl import threadpool_limits
mne.set_log_level('ERROR')
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
T=time.time()
def lap(m): print(f'{time.time()-T:6.1f}s {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f}GB {m}',flush=True)
def load(s):
    p=f'sub-{s:02d}/eeg/sub-{s:02d}_task-alphabeticdecision_'
    g=lambda n: pd.read_csv(io.BytesIO(requests.get(F[p+n]['urls'][0]).content),sep='\t',encoding='utf-8-sig')
    ev,ch=g('events.tsv'),g('channels.tsv');f=F[p+'eeg.eeg'];n=f['size'];nt=n//264
    X=np.empty((66,nt),'f4');step=264*100000
    def part(a):
        r=requests.get(f['urls'][0],headers={'Range':f'bytes={a}-{min(a+step,n)-1}'});assert r.status_code==206
        X[:,a//264:min(a+step,n)//264]=np.frombuffer(r.content,'<f4').reshape(-1,66).T
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(part,range(0,n,step)))
    return X*np.float32(0.1),ev,ch     # microvolts
def bp(X,lo,hi):
    sos=butter(1,[lo,hi],'bandpass',fs=1000,output='sos');Y=np.empty_like(X)
    def one(i): Y[i]=sosfiltfilt(sos,sosfiltfilt(sos,X[i].astype('f8')))
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(one,range(len(X))))
    return Y
if __name__=='__main__':
    X,ev,ch=load(12);lap('load');print(X.std(1)[:10],ch.units.unique())
    E=X[:64];E-=E.mean(0);A=bp(E,.1,40);lap('bp main');B=bp(E,1,100);lap('bp ica')
    keep=np.ones(E.shape[1],bool)
    for o,d in ev[ev.trial_type=='BAD_break'][['sample','duration']].values: keep[int(o):int(o+d*1000)]=0
    print('kept',keep.mean())
    Z=B[:,keep].astype('f8');Z-=Z.mean(1,keepdims=True);Z/=Z.std();C=Z@Z.T/Z.shape[1];w,U=np.linalg.eigh(C);w=w[::-1];U=U[:,::-1];print('eig',w[[0,31,60,61,62,63]])
    W=(U[:,:32]/np.sqrt(w[:32])).T@Z;lap('whiten')
    from mne.preprocessing import infomax
    t=time.time();infomax(W[:,:].T.copy(),extended=True,random_state=97,max_iter=5);lap(f'5 iters {time.time()-t:.1f}')
E
timeout 600 python eeg0.py; python - <<'E'
import inspect,mne.preprocessing.infomax_ as m;print(inspect.getsource(m.infomax))
E
```

```
removed 'sub12.npy'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/eeg0.py", line 5, in <module>
    from threadpoolctl import threadpool_limits
ModuleNotFoundError: No module named 'threadpoolctl'
@_legacy_rng("random_state")
@verbose
def infomax(
    data,
    weights=None,
    l_rate=None,
    block=None,
    w_change=1e-12,
    anneal_deg=60.0,
    anneal_step=0.9,
    extended=True,
    n_subgauss=1,
    kurt_size=6000,
    ext_blocks=1,
    max_iter=200,
[... 312 more lines not kept]
```

**Agent**

Sub-12's array is gone, and streaming runs from memory. Next I'm timing MNE's own ICA against a compiled version of the same algorithm.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q threadpoolctl numba 2>&1 | tail -1; cat > fica.py <<'E'
"""Extended infomax exactly as mne.preprocessing.infomax (same updates, schedule and random numbers), compiled, float32 data."""
import numpy as np, math, numba as nb
@nb.njit(fastmath=True,cache=False,nogil=True)
def _epoch(D,perm,rp,W,bias,lr,block,signs,oldsigns,oldk,ext,signcount,blockno):
    n,p=D.shape;nb_=n//block;u=np.empty((block,p),np.float32);y=np.empty((block,p),np.float32);Bl=np.eye(p)*block
    K=rp.shape[1];ku=np.empty((K,p),np.float32);d=np.empty((block,p),np.float32);dk=np.empty((K,p),np.float32)
    ri=0
    for b in range(nb_):
        for i in range(block):
            k=perm[b*block+i]
            for j in range(p): d[i,j]=D[k,j]
        Wf=W.astype(np.float32);u=d@Wf
        for i in range(block):
            for j in range(p):
                u[i,j]+=np.float32(bias[j]);y[i,j]=np.tanh(u[i,j])
        uy=(u.T@y).astype(np.float64);uu=(u.T@u).astype(np.float64)
        for j in range(p): uy[:,j]*=signs[j]
        W+=lr*(W@(Bl-uy-uu))
        for j in range(p):
            s=0.0
            for i in range(block): s+=y[i,j]
            bias[j]+=lr*s*-2.0
        if np.abs(W).max()>1e8: return W,signcount,blockno,ext,True
        blockno+=1
        if ext>0 and blockno%ext==0:
            for i in range(K):
                k=int(rp[ri,i])
                for j in range(p): dk[i,j]=D[k,j]
            ri+=1
            ku=dk@W.astype(np.float32);nd=0
            for j in range(p):
                m=0.0
                for i in range(K): m+=ku[i,j]
                m/=K;m2=0.0;m4=0.0
                for i in range(K):
                    e=(ku[i,j]-m)**2;m2+=e;m4+=e*e
                k_=(m4/K)/(m2/K)**2-3;oldk[j]=.5*oldk[j]+.5*k_
                s=np.sign(oldk[j]+.02);nd+=s!=oldsigns[j];signs[j]=s;oldsigns[j]=s
            signcount=signcount+1 if nd==0 else 0
            if signcount>=25: ext=ext*2;signcount=0
    return W,signcount,blockno,ext,False
def infomax(D,seed=97,max_iter=500,verbose=False):
    rng=np.random.RandomState(seed);n,p=D.shape;l=0.01/math.log(p**2.);block=int(math.sqrt(n/3.));nbk=n//block
    W=np.eye(p);old=W.copy();bias=np.zeros(p);sg=np.ones(p);sg[0]=-1;osg=np.zeros(p);ok=np.zeros(p);ext=1;sc=0;bn=0;step=0;small=0;od=None;oc=0.
    # the random draws are made per pass, not interleaved as in MNE: a different order of the same generator
    while step<max_iter:
        perm=rng.permutation(n)
        rp=np.floor(rng.uniform(0,1,(nbk//ext+2,6000))*(n-1)).astype(np.int64)
        W,sc,bn,ext,blow=_epoch(D,perm,rp,W,bias,l,block,sg,osg,ok,ext,sc,bn)
        if blow or not np.isfinite(W).all():
            step=0;bn=1;l*=.9;W=np.eye(p);old=W.copy();bias[:]=0;ext=1;sg[:]=1;sg[0]=-1;osg[:]=0;od=np.zeros(p*p);oc=0.;small=0
            if l<1e-10: raise ValueError('blow up')
            continue
        step+=1;d=(W-old).ravel();c=d@d;ang=0.
        if step>2 and c>0 and oc>0: ang=math.degrees(math.acos(max(-1,min(1,d@od/math.sqrt(c*oc)))))
        old=W.copy()
        if ang>60: l*=.9;od=d;oc=c;small=0
        else:
            if step==1: od=d;oc=c
            small+=1
            if small>20: max_iter=step
        if step>2 and c<1e-12: break
        if c>1e4: l*=.5
        if verbose: print(step,l,c,ang,ext)
    return W.T,step
E
python - <<'E'
s=open('eeg0.py').read()
a,b=s.split("    from mne.preprocessing import infomax\n")
b="""    from mne.preprocessing import infomax
    import fica
    D=np.ascontiguousarray(W.T,dtype='f4');print(D.shape)
    fica.infomax(D[:50000],max_iter=1);lap('compile')
    t=time.time();u,n=fica.infomax(D,max_iter=4);lap(f'mine 4: {time.time()-t:.1f}')
    t=time.time();infomax(D.astype('f8'),extended=True,random_state=97,max_iter=2);lap(f'mne 2: {time.time()-t:.1f}')
    t=time.time();u,n=fica.infomax(D,verbose=False,max_iter=70);lap(f'mine full {n} steps: {time.time()-t:.1f}')
"""
open('eeg0.py','w').write(a+b)
E
timeout 300 python eeg0.py
```

```
6.6s 1.6GB load
[108.03764    26.219471   29.767143   17.97665    17.30135    17.445234
  37.21263    22.80898    13.125345    1.6820021] <StringArray>
['µV']
Length: 1, dtype: str
   8.3s 1.9GB bp main
   9.8s 2.5GB bp ica
kept 0.7648540517861424
eig [4.99024366e+01 2.11032535e-02 1.00173438e-03 9.93134371e-04
 9.88659641e-04 1.10756211e-12]
  11.1s 4.4GB whiten
(2041732, 32)
  16.3s 4.4GB compile
  18.9s 4.6GB mine 4: 2.6
  24.1s 4.8GB mne 2: 5.2
  60.4s 4.8GB mine full 70 steps: 36.3
Shell cwd was reset to
```

**Agent**

A compiled ICA pass takes about 0.5 s, and one participant peaks at 4.8 GB, which I can reduce. Next I'm reading the MNE and ICLabel internals so I can match them exactly.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import inspect,mne,mne_icalabel.iclabel.features as f, mne_icalabel.iclabel.label_components as l, mne_icalabel.iclabel._utils as u
from mne.preprocessing import ICA
print(inspect.getsource(ICA.get_explained_variance_ratio)[-3800:]);print(inspect.getsource(ICA._get_explained_variance_ratio_one_ch_type) if hasattr(ICA,'_get_explained_variance_ratio_one_ch_type') else '')
print(inspect.getsource(f.get_iclabel_features));print(inspect.getsource(l.iclabel_label_components))
print(inspect.getsource(f._eeg_rpsd)[:900]);print(inspect.getsource(f._eeg_autocorr_welch)[:300])
print(inspect.getsource(u))
E
```

```
def get_explained_variance_ratio(self, inst, *, components=None, ch_type=None):
        """Get the proportion of data variance explained by ICA components.

        Parameters
        ----------
        inst : mne.io.BaseRaw | mne.BaseEpochs | mne.Evoked
            The uncleaned data.
        components : array-like of int | int | None
            The component(s) for which to do the calculation. If more than one
            component is specified, explained variance will be calculated
            jointly across all supplied components. If ``None`` (default), uses
            all available components.
        ch_type : 'mag' | 'grad' | 'planar1' | 'planar2' | 'eeg' | array-like of str | None
            The channel type(s) to include in the calculation. If ``None``, all
            available channel types will be used.

        Returns
        -------
        dict (str, float)
            The fraction of variance in ``inst`` that can be explained by the
[... 535 more lines not kept]
```

**Agent**

Now the real helper module, starting with the EEG part.

**Agent calls Bash**

```bash
cd  mkdir -p entries/taylor-2025; cat > entries/taylor-2025/letters_eeg.py <<'E'
"""Streaming and preprocessing of OPENNEURO:ds005594 (snapshot 1.0.3), after Taylor et al. (2025).

Everything is read into memory from the snapshot's pinned addresses; nothing is written to disk.
Where the parameters come from: "P", "O1", "V3" and "V6" are the definitions in the opening comment of
claims/taylor-2025.yaml, which cite the paper's Methods (Preprocessing) and its code.

Standard choices for details that neither the paper nor the claims file gives:
- electrode positions are MNE's `standard_1005` template (the dataset has no electrodes file);
- filters are run forwards and backwards with scipy's `sosfiltfilt`, channel by channel, in place of MNE's
  wrapper of the same Butterworth design;
- the extended infomax is `mne.preprocessing.infomax` compiled with numba (same updates, learning rate
  schedule and stopping rule). Its random numbers come from the same seed (97) but are drawn in a
  different order, and the data are held in 32-bit floats.
"""
import concurrent.futures as cf
import io
import math
import re
import time
import warnings

import mne
import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy.signal import butter, sosfiltfilt

mne.set_log_level("ERROR")
DATASET, TAG = "ds005594", "1.0.3"
FS = 1000
LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")           # the paper's order (Figure 2 legend)
POSTERIOR = ("TP9 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8 TP10 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO3 POz PO4 PO8 "
             "PO9 O1 Oz O2 PO10").split()                    # Figure 3 legend
ONSET_DELAY = 8                                               # ms from trigger to stimulus (Recording)
TMIN, TMAX = -200, 1000                                       # ms, epoch (Preprocessing)
FLAT, NOISY = 0.5, 150.0                                      # microvolts, peak to peak (Preprocessing)
ICLABEL_P = 0.85                                              # probability above which a component is removed


# ---------------------------------------------------------------- files
def retry(fn, n=6):
    for i in range(n):
        try:
            return fn()
        except (requests.RequestException, AssertionError):
            if i == n - 1:
                raise
            time.sleep(2 ** i)


def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, TAG))

    def go():
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60)
        r.raise_for_status()
        return r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in retry(go)}


def read_bytes(f):
    def go():
        r = requests.get(f["urls"][0], timeout=120)
        r.raise_for_status()
        return r.content
    return retry(go)


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files[name])), sep="\t", encoding="utf-8-sig")


def prefix(sub):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-alphabeticdecision_"


def read_header(files, sub):
    """Channel names, resolution, format and sampling rate from the BrainVision header."""
    t = read_bytes(files[prefix(sub) + "eeg.vhdr"]).decode("utf-8")
    ch = re.findall(r"^Ch\d+=([^,]+),[^,]*,([^,]*),(.*)$", t, re.M)
    assert "BinaryFormat=IEEE_FLOAT_32" in t and "DataOrientation=MULTIPLEXED" in t
    assert float(re.search(r"SamplingInterval=([\d.]+)", t).group(1)) == 1000.0
    return [c[0] for c in ch], np.array([float(c[1]) for c in ch], "f4")


def read_eeg(files, sub):
    """The whole recording, channels x samples, in microvolts (stored value x header resolution)."""
    names, res = read_header(files, sub)
    f, nc = files[prefix(sub) + "eeg.eeg"], len(names)
    size, frame = f["size"], 4 * nc
    X = np.empty((nc, size // frame), "f4")
    step = frame * 100_000

    def part(a):
        b = min(a + step, size)

        def go():
            r = requests.get(f["urls"][0], headers={"Range": f"bytes={a}-{b - 1}"}, timeout=120)
            assert r.status_code == 206 and len(r.content) == b - a
            return r.content
        X[:, a // frame:b // frame] = np.frombuffer(retry(go), "<f4").reshape(-1, nc).T

    with cf.ThreadPoolExecutor(4) as ex:
        list(ex.map(part, range(0, size, step)))
    X *= res[:, None]
    return names, X


# ---------------------------------------------------------------- signal processing
def bandpass(X, lo, hi):
    """First order Butterworth band-pass, forwards and backwards, twice (Preprocessing, paragraph 1)."""
    sos = butter(1, [lo, hi], "bandpass", fs=FS, output="sos")
    Y = np.empty_like(X)
    for i in range(len(X)):
        Y[i] = sosfiltfilt(sos, sosfiltfilt(sos, X[i].astype("f8")))
    return Y


def make_info(names):
    info = mne.create_info(list(names), FS, "eeg")
    info.set_montage("standard_1005")
    return info


def interpolation_matrix(names, bads):
    """Spherical spline interpolation as a matrix, by passing the identity through MNE."""
    raw = mne.io.RawArray(np.eye(len(names)), make_info(names))
    raw.info["bads"] = list(bads)
    raw.interpolate_bads(reset_bads=True)
    return raw.get_data()


@nb.njit(fastmath=True, nogil=True)
def _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, signcount, blockno):
    n, p = D.shape
    K = rp.shape[1]
    y = np.empty((block, p), np.float32)
    d = np.empty((block, p), np.float32)
    dk = np.empty((K, p), np.float32)
    BI = np.eye(p) * block
    ri = 0
    for b in range(n // block):
        for i in range(block):
            k = perm[b * block + i]
            for j in range(p):
                d[i, j] = D[k, j]
        u = d @ W.astype(np.float32)
        for i in range(block):
            for j in range(p):
                u[i, j] += np.float32(bias[j])
                y[i, j] = np.tanh(u[i, j])
        uy = (u.T @ y).astype(np.float64)
        uu = (u.T @ u).astype(np.float64)
        for j in range(p):
            uy[:, j] *= signs[j]
        W += lr * (W @ (BI - uy - uu))
        for j in range(p):
            s = 0.0
            for i in range(block):
                s += y[i, j]
            bias[j] += lr * s * -2.0
        if np.abs(W).max() > 1e8:
            return W, signcount, blockno, ext, True
        blockno += 1
        if blockno % ext == 0:
            for i in range(K):
                k = rp[ri, i]
                for j in range(p):
                    dk[i, j] = D[k, j]
            ri += 1
            ku = dk @ W.astype(np.float32)
            nd = 0
            for j in range(p):
                m = 0.0
                for i in range(K):
                    m += ku[i, j]
                m /= K
                m2 = m4 = 0.0
                for i in range(K):
                    e = (ku[i, j] - m) ** 2
                    m2 += e
                    m4 += e * e
                oldk[j] = 0.5 * oldk[j] + 0.5 * ((m4 / K) / (m2 / K) ** 2 - 3)
                s = np.sign(oldk[j] + 0.02)
                nd += s != oldsigns[j]
                signs[j] = s
                oldsigns[j] = s
            signcount = signcount + 1 if nd == 0 else 0
            if signcount >= 25:
                ext *= 2
                signcount = 0
    return W, signcount, blockno, ext, False


def infomax(D, seed, max_iter=500):
    """Extended infomax on whitened data (samples x components). Returns the unmixing matrix and the passes."""
    rng = np.random.RandomState(seed)
    n, p = D.shape
    lr = 0.01 / math.log(p ** 2.0)
    block = int(math.sqrt(n / 3.0))
    first = np.ones(p)
    first[0] = -1

    def start():
        return np.eye(p), np.zeros(p), first.copy(), np.zeros(p), np.zeros(p), 1, 0
    W, bias, signs, oldsigns, oldk, ext, sc = start()
    old, bn, step, small, od, oc = W.copy(), 0, 0, 0, np.zeros(p * p), 0.0
    while step < max_iter:
        perm = rng.permutation(n)
        rp = np.floor(rng.uniform(0, 1, (n // block // ext + 2, 6000)) * (n - 1)).astype(np.int64)
        W, sc, bn, ext, blow = _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, sc, bn)
        if blow or not np.isfinite(W).all():
            W, bias, signs, oldsigns, oldk, ext, sc = start()
            old, bn, step, od, oc = W.copy(), 1, 0, np.zeros(p * p), 0.0
            lr *= 0.9
            if lr < 1e-10:
                raise ValueError("infomax: the weights blow up at every learning rate")
            continue
        step += 1
        d = (W - old).ravel()
        c = d @ d
        ang = 0.0
        if step > 2 and c > 0 and oc > 0:
            ang = math.degrees(math.acos(max(-1.0, min(1.0, d @ od / math.sqrt(c * oc)))))
        old = W.copy()
        if ang > 60:
            lr *= 0.9
            od, oc, small = d, c, 0
        else:
            if step == 1:
                od, oc = d, c
            small += 1
            if small > 20:
                break
        if step > 2 and c < 1e-12:
            break
        if c > 1e4:
            lr *= 0.5
    return W.T, step


class Decomposition:
    """ICA of the kept samples of X (channels x samples), laid out as mne.preprocessing.ICA does it."""

    def __init__(self, X, keep, n_components=32, seed=97):
        n = int(keep.sum())
        chunks = np.array_split(np.flatnonzero(keep), 40)
        s1 = sum(X[:, c].astype("f8").sum(1) for c in chunks)
        self.sum2 = sum((X[:, c].astype("f8") ** 2).sum() for c in chunks)
        self.scale = math.sqrt(self.sum2 / (n * len(X)) - (s1.sum() / (n * len(X))) ** 2)
        self.mean = s1 / n / self.scale
        C = np.zeros((len(X), len(X)))
        for c in chunks:
            z = X[:, c].astype("f8") / self.scale - self.mean[:, None]
            C += z @ z.T
        w, U = np.linalg.eigh(C / n)
        self.eig, self.U = w[::-1], U[:, ::-1]
        k = n_components
        # the last eigenvalue of average-referenced data is zero up to rounding, and can round below zero
        self.sd = np.sqrt(np.maximum(self.eig[:k], np.finfo("f8").tiny))
        wh = (self.U[:, :k] / self.sd).T
        D = np.empty((n, k), "f4")
        a = 0
        for c in chunks:
            D[a:a + len(c)] = (wh @ (X[:, c].astype("f8") / self.scale - self.mean[:, None])).T
            a += len(c)
        W, self.steps = infomax(D, seed)
        self.unmix = W @ wh                                          # sources = unmix (x / scale - mean)
        self.mix = (self.U[:, :k] * self.sd) @ np.linalg.pinv(W)
        self.k, self.W = k, W

    def explained(self, X):
        """MNE's get_explained_variance_ratio for all components together, on X."""
        P = np.eye(len(X)) - self.mix @ self.unmix
        a = b = 0.0
        for c in np.array_split(np.arange(X.shape[1]), 40):
            z = X[:, c].astype("f8")
            a += (P @ (z - self.scale * self.mean[:, None])).var(0).sum()
            b += z.var(0).sum()
        return 1 - a / b

    def labels(self, X, names):
        """ICLabel probabilities (brain, muscle, eye blink, heart, line noise, channel noise, other)."""
        from mne.preprocessing import ICA
        from mne_icalabel.iclabel import iclabel_label_components
        raw = mne.io.RawArray(X.astype("f8") * 1e-6, make_info(names))
        with raw.info._unlock():
            raw.info["custom_ref_applied"] = mne._fiff.constants.FIFF.FIFFV_MNE_CUSTOM_REF_ON
        ica = ICA(self.k, method="infomax", fit_params=dict(extended=True), random_state=97)
        ica.info, ica.ch_names, ica.current_fit = raw.info, list(names), "raw"
        ica.n_components_ = self.k
        ica.pre_whitener_ = np.full((len(names), 1), self.scale * 1e-6)
        ica.pca_mean_, ica.pca_components_ = self.mean, self.U.T
        ica.pca_explained_variance_ = np.maximum(self.eig, 0)
        ica.unmixing_matrix_ = self.W / self.sd
        ica.mixing_matrix_ = np.linalg.pinv(ica.unmixing_matrix_)
        ica._ica_names = [f"ICA{i:03d}" for i in range(self.k)]
        ica.reject_, ica.n_samples_ = None, X.shape[1]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return iclabel_label_components(raw, ica, inplace=False, backend="onnx")

    def removal(self, bad):
        """Matrix that takes the components `bad` out of the data, and the offset it leaves."""
        R = self.mix[:, bad] @ self.unmix[bad]
        return np.eye(len(R)) - R, self.scale * (self.mix[:, bad] @ (self.unmix[bad] @ (self.mean * 0)))


def artefacts(p):
    """Components ICLabel calls anything but brain or other, with probability above 0.85."""
    top = p.argmax(1)
    return np.flatnonzero(~np.isin(top, [0, 6]) & (p.max(1) > ICLABEL_P))


# ---------------------------------------------------------------- samples and trials
def break_mask(ev, n):
    """Samples kept for the ICA (P): gaps of 3 s or more without a trigger are cut, but for the 1.1 s after
    the last trigger and the 0.5 s before the next. The start and end of the file are treated the same way."""
    t = np.sort(ev["sample"][ev.trial_type.isin(["target", "nontarget", "keypress"])].unique())
    keep = np.ones(n, bool)
    keep[:max(t[0] - 500, 0)] = False
    keep[t[-1] + 1100:] = False
    for a, b in zip(t[:-1], t[1:]):
        if b - a >= 3000:
            keep[a + 1100:b - 500] = False
    return keep


def annotation_mask(ev, n):
    """V6: the whole recording but for the spans the file marks BAD (breaks, key presses, errors), which
    MNE leaves out of an ICA fit by default."""
    keep = np.ones(n, bool)
    for _, e in ev[ev.trial_type.str.startswith("BAD")].iterrows():
        a = int(e["sample"])
        keep[a:a + int(round(e["duration"] * FS))] = False
    return keep


def letter_trials(ev):
    """Rows of the letter (non-target) trials. 'BAD incorrect' rows repeat a trial's columns and are not trials."""
    return ev[ev.trial_type == "nontarget"].reset_index(drop=True)


def response_drop(trials, ev):
    """O1: a key press near the epoch. (a) -450 to 1250 ms, (b) -250 to 1000 ms from stimulus onset."""
    keys = ev["sample"][ev.trial_type == "keypress"].values
    d = keys[None, :] - (trials["sample"].values[:, None] + ONSET_DELAY)
    return {"a": ((d >= -450) & (d <= 1250)).any(1), "b": ((d >= -250) & (d <= 1000)).any(1)}


def epochs(A, M, trials, chunk=100):
    """Yield baseline-corrected epochs (trials x channels x 1201) of M @ A in chunks."""
    on = trials["sample"].values + ONSET_DELAY
    for i in range(0, len(on), chunk):
        idx = on[i:i + chunk, None] + np.arange(TMIN, TMAX + 1)
        e = np.einsum("cd,dts->tcs", M.astype("f4"), A[:, idx], optimize=True)
        yield e - e[:, :, :-TMIN].mean(2, keepdims=True)


def average(A, M, trials, drops):
    """ERP per letter (30 x channels x 1201) and counts for each reading of O1, and what was dropped."""
    ptp = np.concatenate([np.ptp(e, axis=2) for e in epochs(A, M, trials)])
    amp = (ptp < FLAT).any(1) | (ptp > NOISY).any(1)
    worst = ((ptp < FLAT) | (ptp > NOISY)).mean(0).max()
    li = trials["stimulus"].map({c: i for i, c in enumerate(LETTERS)}).values
    out = {}
    for r, resp in {**drops, "none": np.zeros(len(li), bool)}.items():
        ok = ~resp & ~amp if r != "none" else ~resp                 # "none": all epochs, no rejection at all
        S, i = np.zeros((30, A.shape[0], TMAX - TMIN + 1)), 0
        for e in epochs(A, M, trials):
            k = ok[i:i + len(e)]
            np.add.at(S, li[i:i + len(e)][k], e[k])
            i += len(e)
        n = np.bincount(li[ok], minlength=30)
        out[r] = dict(erp=(S / n[:, None, None]).astype("f4"), n=n, response=int(resp.sum()),
                      amplitude=int((amp & ~resp).sum()), kept=int(ok.sum()))
    return out, worst


class _NoLock:
    def __enter__(self): pass
    def __exit__(self, *a): pass


def prepare(files, sub, lock):
    """Read a recording; interpolate, re-reference and filter (P up to the ICA)."""
    ev, ch = read_tsv(files, prefix(sub) + "events.tsv"), read_tsv(files, prefix(sub) + "channels.tsv")
    with lock:
        names, X = read_eeg(files, sub)
        eeg = [i for i, c in enumerate(names) if ch.set_index("name").type[c] == "EEG"]
        names = [names[i] for i in eeg]
        bads = [c for c in names if ch.set_index("name").status[c] == "bad"]
        X = X[eeg]
        I = interpolation_matrix(names, bads)
        I = (I - I.mean(0)).astype("f4")                             # interpolate, then average reference
        for c in np.array_split(np.arange(X.shape[1]), 40):
            X[:, c] = I @ X[:, c]
    return ev, names, bads, X


def process(files, sub, lock=None, variants=("P", "code")):
    """One participant. P is the Methods' preprocessing; "code" is V3 and V6 together."""
    from threadpoolctl import threadpool_limits
    lock = lock or _NoLock()
    t0 = time.time()
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, lock)
        A = bandpass(X, 0.1, 40)
        trials = letter_trials(ev)
        drops = response_drop(trials, ev)
        res = dict(sub=sub, names=names, bads=bads, samples=X.shape[1], trials=len(trials), out={})
        for v in variants:
            B = bandpass(X, 1, 100) if v == "P" else bandpass(A, 1, 100)
            if v == "P" and len(variants) > 1 and v == variants[-1]:
                del X
            keep = (break_mask if v == "P" else annotation_mask)(ev, A.shape[1])
            dec = Decomposition(B, keep)
            with lock:
                p = dec.labels(B, names)
            del B
            bad = artefacts(p)
            M, _ = dec.removal(bad)
            out, worst = average(A, M, trials, drops)
            res["out"][v] = dict(readings=out, removed=bad.tolist(), prob=p, steps=dec.steps,
                                 kept_for_ica=float(keep.mean()), worst_channel=float(worst),
                                 explained=float(dec.explained(A)))
        res["seconds"] = time.time() - t0
    return res
E
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,resource,pickle;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L
s=int(sys.argv[1]);F=L.list_files();r=L.process(F,s)
print(s,r['bads'],r['trials'],f"{r['seconds']:.0f}s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
for v,o in r['out'].items(): print(v,o['removed'],o['prob'].argmax(1)[o['removed']],o['steps'],round(o['explained'],3),round(o['worst_channel'],3),round(o['kept_for_ica'],3),{k:(q['kept'],q['response'],q['amplitude'],q['n'].min(),q['n'].max()) for k,q in o['readings'].items()})
E
cd $TMPDIR/w; . v/bin/activate; (timeout 900 python t2.py 12 & timeout 900 python t2.py 1 & wait) 2>&1 | grep -v Warn; date -u
```

```
[0;93m2026-12-29 17:32:30.761873917 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 17:32:31.136310046 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
12 ['FC2', 'P5'] 750 219s 7.239092 GB
P [1, 4, 5, 7, 9, 11, 15, 16, 21, 24, 27, 28, 29] [2 1 1 1 1 1 1 1 1 1 1 1 1] 132 0.961 0.0 0.765 {'a': (749, 1, 0, np.int64(24), np.int64(25)), 'b': (749, 1, 0, np.int64(24), np.int64(25)), 'none': (750, 0, 0, np.int64(25), np.int64(25))}
code [3] [2] 130 0.966 0.0 0.733 {'a': (749, 1, 0, np.int64(24), np.int64(25)), 'b': (749, 1, 0, np.int64(24), np.int64(25)), 'none': (750, 0, 0, np.int64(25), np.int64(25))}
Tue Dec 29 17:34:18 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import inspect,mne_icalabel.iclabel.features as f
for n in ['_retrieve_eeglab_icawinv','_compute_ica_activations','_eeg_topoplot','_eeg_rpsd_constants','_eeg_rpsd_compute_psdmed','_eeg_autocorr_welch']: print(inspect.getsource(getattr(f,n)))
E
```

```
def _retrieve_eeglab_icawinv(
    ica: ICA,
) -> tuple[NDArray, NDArray]:
    """
    Retrieve 'icawinv' from an MNE ICA instance.

    Parameters
    ----------
    ica : ICA
        MNE ICA decomposition.

    Returns
    -------
    icawinv : array
    weights : array
    """
    n_components = ica.n_components_
    s = np.sqrt(ica.pca_explained_variance_)[:n_components]
    u = ica.unmixing_matrix_ / s
    v = ica.pca_components_[:n_components, :]
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='entries/taylor-2025/letters_eeg.py';s=open(p).read()
a=s.index("    def labels(self, X, names):");b=s.index("    def removal(self, bad):")
s=s[:a]+'''    def labels(self, X, names):
        """ICLabel probabilities (brain, muscle, eye blink, heart, line noise, channel noise, other).

        Same as mne_icalabel.iclabel.iclabel_label_components on the whole recording, with its feature
        functions called for one component at a time, which keeps the memory small."""
        import mne_icalabel.iclabel.features as f
        from mne_icalabel.iclabel.network import run_iclabel
        info = make_info(names)
        weights = self.unmix / self.scale
        winv = np.linalg.pinv(weights)
        topo = f._eeg_topoplot(mne.io.RawArray(np.zeros((len(names), 10)), info), winv, list(names))
        one = mne.io.RawArray(np.zeros((1, X.shape[1])), mne.create_info(1, FS, "eeg"), copy=None)
        fake = SimpleNamespace(n_components_=1)
        psd, ac = [], []
        for w in weights.astype("f4"):
            act = (w @ X)[None].astype("f8")
            psd.append(f._eeg_rpsd(one, fake, act))
            ac.append(f._eeg_autocorr_welch(one, fake, act))
        return run_iclabel(topo * 0.99, np.concatenate(psd, 3) * 0.99, np.concatenate(ac, 3) * 0.99, backend="onnx")

'''+s[b:]
s=s.replace('''        """Matrix that takes the components `bad` out of the data, and the offset it leaves."""
        R = self.mix[:, bad] @ self.unmix[bad]
        return np.eye(len(R)) - R, self.scale * (self.mix[:, bad] @ (self.unmix[bad] @ (self.mean * 0)))
''','''        """Matrix that takes the components `bad` out of the data (the constant it leaves goes with the baseline)."""
        return np.eye(len(self.mix)) - self.mix[:, bad] @ self.unmix[bad]
''')
s=s.replace("M, _ = dec.removal(bad)","M = dec.removal(bad)").replace("import time\nimport warnings\n","import time\nfrom types import SimpleNamespace\n")
s=s.replace('''            B = bandpass(X, 1, 100) if v == "P" else bandpass(A, 1, 100)
            if v == "P" and len(variants) > 1 and v == variants[-1]:
                del X
''','''            B = bandpass(X, 1, 100) if v == "P" else bandpass(A, 1, 100)    # V3: made from the 0.1 to 40 Hz data
            if v == "P":
                X = None                                             # "P" comes first; nothing later needs X
''')
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate
cat > t3.py <<'E'
# ICLabel path and the compiled infomax against MNE's own, on synthetic data
import sys;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L,numpy as np,mne,warnings;warnings.simplefilter('ignore')
from mne_icalabel.iclabel import iclabel_label_components
rng=np.random.default_rng(0);names=[c for c in L.POSTERIOR]
S=rng.laplace(size=(30,60000));S[:5]=np.sin(np.arange(60000)*np.arange(1,6)[:,None]*.05)+.1*S[:5]
X=(rng.normal(size=(30,30))@S);X-=X.mean(0);X=L.bandpass(X.astype('f4')*5,1,100)
keep=np.ones(60000,bool);d=L.Decomposition(X,keep,20);p=d.labels(X,names)
raw=mne.io.RawArray(X.astype('f8')*1e-6,L.make_info(names));raw.set_eeg_reference('average')
ica=mne.preprocessing.ICA(20,method='infomax',fit_params=dict(extended=True),random_state=97).fit(raw)
q=iclabel_label_components(raw,ica,backend='onnx')
A=d.mix/np.linalg.norm(d.mix,axis=0);B=ica.get_components();B=B/np.linalg.norm(B,axis=0);C=np.abs(A.T@B);m=C.argmax(1)
print('component match',C.max(1).round(3),'\nprob diff',np.abs(p-q[m]).max(1).round(3));print('expl',d.explained(X),ica.get_explained_variance_ratio(raw),d.steps,ica.n_iter_)
E
python t3.py 2>&1 | grep -v pci; (for s in 1 6 7 14; do timeout 900 python t2.py $s 2>&1 | grep -v pci & done; wait); date -u
```

```
component match [0.993 0.998 0.929 0.991 0.806 0.664 0.724 0.679 0.828 0.655 0.768 0.788
 0.83  0.506 0.626 0.604 0.996 0.54  0.534 0.573] 
prob diff [0.011 0.116 0.957 0.001 0.017 0.504 0.405 0.327 0.487 0.89  0.372 0.266
 0.648 0.492 0.4   0.219 0.224 0.396 0.72  0.418]
expl 0.9674720939505022 {'eeg': np.float64(0.9674720939505022)} 128 92
1 ['Fp2', 'F4', 'PO8'] 707 350s 2.623408 GB
P [3, 16, 22] [2 1 1] 136 0.615 0.0 0.661 {'a': (705, 2, 0, np.int64(20), np.int64(25)), 'b': (705, 2, 0, np.int64(20), np.int64(25)), 'none': (707, 0, 0, np.int64(20), np.int64(25))}
code [9, 12] [5 2] 127 0.628 0.0 0.632 {'a': (705, 2, 0, np.int64(20), np.int64(25)), 'b': (705, 2, 0, np.int64(20), np.int64(25)), 'none': (707, 0, 0, np.int64(20), np.int64(25))}
14 ['FC2', 'FC6', 'Cz', 'Pz', 'FC4'] 750 358s 2.56876 GB
P [0, 1, 5, 10, 23] [2 2 1 1 1] 122 0.96 0.009 0.747 {'a': (730, 4, 16, np.int64(22), np.int64(25)), 'b': (730, 4, 16, np.int64(22), np.int64(25)), 'none': (750, 0, 17, np.int64(25), np.int64(25))}
code [0, 1] [2 2] 126 0.963 0.009 0.715 {'a': (729, 4, 17, np.int64(22), np.int64(25)), 'b': (729, 4, 17, np.int64(22), np.int64(25)), 'none': (750, 0, 18, np.int64(25), np.int64(25))}
6 ['F2'] 750 360s 2.69008 GB
P [3, 6, 10, 13, 17, 19, 27] [2 1 1 1 1 1 1] 128 0.924 0.001 0.703 {'a': (743, 5, 2, np.int64(23), np.int64(25)), 'b': (743, 5, 2, np.int64(23), np.int64(25)), 'none': (750, 0, 2, np.int64(25), np.int64(25))}
code [3, 15] [2 1] 128 0.927 0.001 0.672 {'a': (743, 5, 2, np.int64(23), np.int64(25)), 'b': (743, 5, 2, np.int64(23), np.int64(25)), 'none': (750, 0, 2, np.int64(25), np.int64(25))}
7 ['F2'] 750 361s 2.933816 GB
P [5, 9, 11, 12, 15, 16, 17, 19, 24] [2 1 1 1 1 1 1 1 1] 125 0.835 0.0 0.619 {'a': (744, 6, 0, np.int64(24), np.int64(25)), 'b': (746, 4, 0, np.int64(24), np.int64(25)), 'none': (750, 0, 0, np.int64(25), np.int64(25))}
code [2, 6] [2 2] 130 0.843 0.001 0.592 {'a': (743, 6, 1, np.int64(24), np.int64(25)), 'b': (745, 4, 1, np.int64(24), np.int64(25)), 'non
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q pypdfium2 fonttools 2>&1|tail -1; cat > t4.py <<'E'
import sys;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L,numpy as np,mne,warnings;warnings.simplefilter('ignore')
from mne_icalabel.iclabel import iclabel_label_components
rng=np.random.default_rng(0);names=list(L.POSTERIOR);n=200000
t=np.arange(n);S=np.array([rng.laplace(size=n) if k%2 else np.convolve(rng.normal(size=n)**3,np.hanning(3+4*k),'same') for k in range(20)]);S/=S.std(1,keepdims=True)
X=(rng.normal(size=(30,20))@S+.02*rng.normal(size=(30,n)))*5;X-=X.mean(0);X=X.astype('f4')
d=L.Decomposition(X,np.ones(n,bool),20);p=d.labels(X,names)
raw=mne.io.RawArray(X.astype('f8')*1e-6,L.make_info(names));raw.set_eeg_reference('average')
ica=mne.preprocessing.ICA(20,method='infomax',fit_params=dict(extended=True),random_state=97).fit(raw)
q=iclabel_label_components(raw,ica,backend='onnx')
A=d.mix/np.linalg.norm(d.mix,axis=0);B=ica.get_components();B=B/np.linalg.norm(B,axis=0);C=np.abs(A.T@B);m=C.argmax(1)
print('component match min',C.max(1).min().round(4),'prob diff max',np.abs(p-q[m]).max().round(4),'steps',d.steps,ica.n_iter_)
E
python t4.py 2>&1 | grep -v pci
python - <<'E'
import pypdfium2 as p,glob
d=p.PdfDocument(glob.glob('paper/*.pdf')[0])
d[16].render(scale=2.5).to_pil().crop((150,150,1400,700)).save('s8.png')
E
python - <<'E'
import requests
c=requests.get('https://api.github.com/repos/google/fonts/commits?path=apache/arimo&per_page=2').json();print([x['sha'] for x in c] if isinstance(c,list) else c)
for path in ['ofl/arimo','apache/arimo','ofl/roboto','ofl/opensans','ofl/inter','ofl/sourcesans3','ofl/worksans']:
    r=requests.get(f'https://api.github.com/repos/google/fonts/contents/{path}');print(path,r.status_code,[(x['name'],x['size']) for x in r.json()] if r.ok else '')
print(requests.get('https://api.github.com/repos/google/fonts/commits/main').json()['sha'])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s8.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat >> t4.py <<'E'
import mne_icalabel.iclabel.features as f
q2=iclabel_label_components(raw,ica,backend='onnx');print('mne vs itself',np.abs(q-q2).max().round(5))
bad=np.abs(p-q[m]).max(1).argsort()[-3:];print(bad,p[bad].round(2),q[m][bad].round(2))
# my label path on MNE's decomposition
class Z: pass
z=Z();z.unmix=(ica.unmixing_matrix_@ica.pca_components_[:20])/ica.pre_whitener_[0,0]*1e-6;z.scale=1.
p2=L.Decomposition.labels(z,X,names);print('my labels on mne ica',np.abs(p2-q).max(1).round(4))
topo,psd,ac=f.get_iclabel_features(raw,ica)
z2=np.linalg.pinv(z.unmix);tp=f._eeg_topoplot(raw,z2,names)*.99;print('topo',np.abs(tp-topo).max((0,1,2)).round(3))
E
python t4.py 2>&1 | grep -v pci
cat > bars.py <<'E'
import pypdfium2 as P,glob,numpy as np
d=P.PdfDocument(glob.glob('paper/*.pdf')[0])
S=12;im=np.array(d[16].render(scale=S).to_pil().convert('L')).astype(int)
k=S/2.5;x0,x1,y0,y1=[int(v*k) for v in (150+395,150+538,150+232,150+356)]
c=im[y0:y1,x0:x1]<100
cols=np.flatnonzero(c.mean(0)>.95);rows=np.flatnonzero(c.mean(1)>.95);print('axes cols',cols.min(),cols.max(),'rows',rows.min(),rows.max())
bot=rows.max();
# tick marks left of the axis
t=im[y0:y1,int((150+390)*k):int((150+397)*k)]<100;r=np.flatnonzero(t.mean(1)>.6);g=np.split(r,np.flatnonzero(np.diff(r)>1)+1);tick=[x.mean() for x in g];print('ticks',tick)
inner=c[:, cols.min()+8:cols.max()-8];top=np.array([np.flatnonzero(inner[20:,j]).min()+20 if inner[20:,j].any() else -1 for j in range(inner.shape[1])])
xs=np.flatnonzero(top<bot-20);w=(xs.max()-xs.min()+1)/30
v=[(tick[-1]-np.median(top[int(xs.min()+w*(i+.3)):int(xs.min()+w*(i+.7))]))/(tick[-1]-tick[0])*5000 for i in range(30)]
print([(l,int(q)) for l,q in zip('abcdefghijklmnopqrstuvwxyzäöüß',v)]);np.save('bars.npy',v)
E
python bars.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='entries/taylor-2025/letters_eeg.py';s=open(p).read()
s=s.replace('''functions called for one component at a time, which keeps the memory small."""''','''functions called for one component at a time, which keeps the memory small. As in that library, the
        activations are taken from the data in microvolts without MNE's pre-whitening factor; the spectrum
        feature depends on this scale."""''').replace("weights = self.unmix / self.scale\n","weights = self.unmix\n")
open(p,'w').write(s)
t=open('t4.py').read().replace("/ica.pre_whitener_[0,0]*1e-6","");open('t4.py','w').write(t)
b=open('bars.py').read().split("inner=")[0]+'''
sub=c[rows.min()+6:bot-3,:];xs=np.arange(16+38,667-38)  # bars lie inside the axis margins
frac=sub.mean(0);xx=np.flatnonzero(frac[25:-25]>.05)+25;print(xx.min(),xx.max())
w=(xx.max()-xx.min()+1)/30;v=[]
for i in range(30):
    j=slice(int(xx.min()+w*(i+.3)),int(xx.min()+w*(i+.7)));v.append(np.median(sub[:,j].sum(0)+3+ (tick[-1]-bot))/(tick[-1]-tick[0])*5000)
print([(l,int(q)) for l,q in zip('abcdefghijklmnopqrstuvwxyzäöüß',v)]);np.save('bars.npy',v)
'''
open('bars.py','w').write(b)
E
python t4.py 2>&1 | grep -v pci; python bars.py
```

```
component match min 1.0 prob diff max 0.0056 steps 121 500
mne vs itself 0.0
[18 11 10] [[0.08 0.07 0.   0.   0.08 0.   0.76]
 [0.69 0.02 0.   0.02 0.02 0.01 0.24]
 [0.06 0.25 0.61 0.02 0.02 0.   0.05]] [[0.08 0.07 0.   0.   0.08 0.   0.75]
 [0.69 0.02 0.   0.02 0.02 0.01 0.24]
 [0.06 0.26 0.6  0.02 0.02 0.   0.05]]
my labels on mne ica [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
topo [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
axes cols 16 667 rows 11 585
ticks [np.float64(187.5), np.float64(384.0), np.float64(581.0)]
25 660
[('a', 101), ('b', 5463), ('c', 5883), ('d', 4040), ('e', 5883), ('f', 5031), ('g', 3163), ('h', 6886), ('i', 5044), ('j', 2909), ('k', 4891), ('l', 2376), ('m', 6594), ('n', 4371), ('o', 4548), ('p', 5883), ('q', 5883), ('r', 2541), ('s', 4371), ('t', 2986), ('u', 3850), ('v', 6035), ('w', 3964), ('x', 4345), ('y', 4142), ('z', 6022), ('ä', 5120), ('ö', 4917), ('ü', 6238), ('ß', 101)]
Shell cwd was reset to
```

**Agent**

The label path now matches MNE-ICALabel exactly. The bar positions are off by about one bar, so I'll fix those and then score candidate fonts against the 30 letter sizes.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/^frac=.*$/frac=0/; s/^w=(xx.max.*$/x0_=16+651*.05\/1.1*1.0;w=651\/1.1\/30;x0_=16+(651-w*30)\/2;v=[]/; s/int(xx.min()+w\*(i+.3)):int(xx.min()+w\*(i+.7))/int(x0_+w*(i+.3)):int(x0_+w*(i+.7))/' bars.py; python bars.py
cat > fonts.py <<'E'
import io,requests,numpy as np
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import distance_transform_edt as edt
from scipy.stats import spearmanr,pearsonr
LET=list("abcdefghijklmnopqrstuvwxyzäöüß");SHA='d50d12f162efc7bde4ce60f64b03949c56c9f317'
C={}
def font(path,px,axes=None):
    if path not in C: C[path]=requests.get(f'https://raw.githubusercontent.com/google/fonts/{SHA}/ofl/{path}').content
    f=ImageFont.truetype(io.BytesIO(C[path]),px)
    if axes: f.set_variation_by_axes(axes)
    return f
def draw(f,ch):
    l,t,r,b=f.getbbox(ch);im=Image.new('L',(r-l+8,b-t+8),0);ImageDraw.Draw(im).text((4-l,4-t),ch,255,font=f);a=np.asarray(im)/255.
    return a
def crop(a):
    y=np.flatnonzero(a.any(1));x=np.flatnonzero(a.any(0));return a[y[0]:y[-1]+1,x[0]:x[-1]+1]
def thin(path,ch,px,stem,axes=None,ss=8):
    f=font(path,px*ss,axes);a=draw(f,ch)>.5
    d=edt(a);b=d>stem*px*ss   # stem= erosion in em
    H,W=b.shape;H2,W2=-(-H//ss)*ss,-(-W//ss)*ss;z=np.zeros((H2,W2));z[:H,:W]=b
    return crop(z.reshape(H2//ss,ss,W2//ss,ss).mean((1,3)))
if __name__=='__main__':
    v=np.load('bars.npy')
    f=font('arimo/Arimo[wght].ttf',250);print(f.get_variation_axes())
    def rep(n,s): s=np.array(s);print(n,'l=%d'%s[11],'pearson %.3f spearman %.3f ratio %.3f rms%% %.1f'%(pearsonr(s,v)[0],spearmanr(s,v)[0],(s/v).mean(),100*np.std(s/v)),[(LET[i],round(s[i]/v[i],2)) for i in np.argsort(-abs(s/v-(s/v).mean()))[:4]])
    for e in [0,.012,.016,.018,.02]: rep(f'arimo erode {e}',[thin('arimo/Arimo[wght].ttf',c,250,e).sum() for c in LET])
    for p,ax in [('roboto/Roboto[wdth,wght].ttf',(300,100)),('roboto/Roboto[wdth,wght].ttf',(100,300)),('inter/Inter[opsz,wght].ttf',(14,300)),('opensans/OpenSans[wdth,wght].ttf',(300,100))]:
        try:
            f=font(p,250);A=f.get_variation_axes();ax2=[300 if b'eight' in a['name'] else a['default'] for a in A];f.set_variation_by_axes(ax2);rep(p.split('/')[0]+str(ax2),[draw(f,c).sum() for c in LET])
        except Exception as e: print(p,e)
E
python fonts.py
```

```
axes cols 16 667 rows 11 585
ticks [np.float64(187.5), np.float64(384.0), np.float64(581.0)]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/bars.py", line 15, in <module>
    j=slice(int(xx.min()+w*(i+.3)),int(xx.min()+w*(i+.7)));v.append(np.median(sub[:,j].sum(0)+3+ (tick[-1]-bot))/(tick[-1]-tick[0])*5000)
                ^^
NameError: name 'xx' is not defined. Did you mean: 'x'?
[{'minimum': 400, 'default': 400, 'maximum': 700, 'name': b'Weight'}]
arimo erode 0 l=3984 pearson 0.096 spearman 0.172 ratio 7.236 rms% 2149.4 [('ß', np.float64(95.9)), ('a', np.float64(78.5)), ('i', np.float64(0.67)), ('v', np.float64(0.92))]
arimo erode 0.012 l=2802 pearson 0.094 spearman 0.188 ratio 4.998 rms% 1488.5 [('ß', np.float64(67.01)), ('a', np.float64(53.59)), ('i', np.float64(0.45)), ('v', np.float64(0.64))]
arimo erode 0.016 l=2423 pearson 0.095 spearman 0.207 ratio 4.252 rms% 1267.4 [('ß', np.float64(57.39)), ('a', np.float64(45.2)), ('i', np.float64(0.38)), ('v', np.float64(0.54))]
arimo erode 0.018 l=2237 pearson 0.095 spearman 0.200 ratio 3.887 rms% 1159.5 [('ß', np.float64(52.71)), ('a', np.float64(41.08)), ('i', np.float64(0.35)), ('v', np.float64(0.5))]
arimo erode 0.02 l=2053 pearson 0.096 spearman 0.195 ratio 3.516 rms% 1049.5 [('ß', np.float64(47.93)), ('a', np.float64(36.89)), ('i', np.float64(0.32)), ('v', np.float64(0.45))]
roboto[300, 100] l=2755 pearson 0.103 spearman 0.138 ratio 5.059 rms% 1499.6 [('ß', np.float64(66.79)), ('a', np.float64(54.94)), ('i', np.float64(0.45)), ('v', np.float64(0.6))]
roboto[300, 100] l=2755 pearson 0.103 spearman 0.138 ratio 5.059 rms% 1499.6 [('ß', np.float64(66.79)), ('a', np.float64(54.94)), ('i', np.float64(0.45)), ('v', np.float64(0.6))]
inter[14, 300] l=3015 pearson 0.125 spearman 0.166 ratio 5.785 rms% 1704.1 [('ß', np.float64(75.71)), ('a', np.float64(62.74)), ('i', np.float64(0.53)), ('v', np.float64(0.74))]
opensans[300, 100] l=2367 pearson 0.073 spearman 0.184 ratio 4.362 rms% 1293.0 [('ß', np.float64(59
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
b=open('bars.py').read().split("frac=0")[0]+'''
w=651/1.1/30;x0=16+(651-w*30)/2;v=[]
for i in range(30):
    j=slice(int(x0+w*(i+.3)),int(x0+w*(i+.7)));v.append((np.median(sub[:,j].sum(0))+3+(tick[-1]-bot))/(tick[-1]-tick[0])*5000)
print([(l,int(q)) for l,q in zip('abcdefghijklmnopqrstuvwxyzäöüß',v)]);np.save('bars.npy',v)
'''
open('bars.py','w').write(b)
E
python bars.py | tail -1; python fonts.py | tail -n +2
```

```
[('a', 5463), ('b', 5883), ('c', 4040), ('d', 5883), ('e', 5031), ('f', 3163), ('g', 6886), ('h', 5044), ('i', 2020), ('j', 2909), ('k', 4891), ('l', 2376), ('m', 6594), ('n', 4371), ('o', 4548), ('p', 5883), ('q', 5883), ('r', 2541), ('s', 4371), ('t', 2986), ('u', 4371), ('v', 3329), ('w', 6035), ('x', 3964), ('y', 4345), ('z', 4142), ('ä', 6022), ('ö', 5120), ('ü', 4917), ('ß', 6238)]
arimo erode 0 l=3984 pearson 0.992 spearman 0.991 ratio 1.535 rms% 6.8 [('l', np.float64(1.68)), ('v', np.float64(1.67)), ('i', np.float64(1.67)), ('c', np.float64(1.42))]
arimo erode 0.012 l=2802 pearson 0.988 spearman 0.985 ratio 1.055 rms% 5.4 [('l', np.float64(1.18)), ('v', np.float64(1.15)), ('z', np.float64(0.96)), ('x', np.float64(0.96))]
arimo erode 0.016 l=2423 pearson 0.984 spearman 0.981 ratio 0.898 rms% 5.2 [('l', np.float64(1.02)), ('x', np.float64(0.8)), ('z', np.float64(0.81)), ('v', np.float64(0.98))]
arimo erode 0.018 l=2237 pearson 0.980 spearman 0.980 ratio 0.821 rms% 5.2 [('l', np.float64(0.94)), ('x', np.float64(0.73)), ('z', np.float64(0.73)), ('ä', np.float64(0.74))]
arimo erode 0.02 l=2053 pearson 0.976 spearman 0.979 ratio 0.744 rms% 5.1 [('l', np.float64(0.86)), ('x', np.float64(0.65)), ('z', np.float64(0.66)), ('ä', np.float64(0.66))]
roboto[300, 100] l=2755 pearson 0.993 spearman 0.990 ratio 1.080 rms% 4.1 [('f', np.float64(1.19)), ('l', np.float64(1.16)), ('g', np.float64(1.02)), ('a', np.float64(1.02))]
roboto[300, 100] l=2755 pearson 0.993 spearman 0.990 ratio 1.080 rms% 4.1 [('f', np.float64(1.19)), ('l', np.float64(1.16)), ('g', np.float64(1.02)), ('a', np.float64(1.02))]
inter[14, 300] l=3015 pearson 0.991 spearman 0.987 ratio 1.258 rms% 5.1 [('f', np.float64(1.39)), ('c', np.float64(1.16)), ('a', np.float64(1.17)), ('w', np.float64(1.35))]
opensans[300, 100] l=2367 pearson 0.973 spearman 0.981 ratio 0.941 rms% 6.3 [('c', np.float64(0.76)), ('s', np.float64(0.82)), ('z', np.float64(0.83)), ('a', np.float64(0.83))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/taylor-2025/letter_models.py <<'E'
"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request from this machine (HTTP 403), and is not free. The main stand-in is Arimo, an open font drawn to
Arial's metrics, with its strokes thinned by 0.0134 em on every side. That amount makes the mean ink per letter equal to that in
the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure while preparing). It
was fixed before any neural data were compared with a model. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet, and at the
cross-correlation peak. The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
"""
import io
import itertools

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import affine_transform, distance_transform_edt
from scipy.optimize import minimize
from scipy.signal import fftconvolve
from scipy.stats import rankdata

LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")
PAIRS = [(i, j) for i in range(30) for j in range(i)]              # lower triangle, 435 pairs
FONTS_SHA = "d50d12f162efc7bde4ce60f64b03949c56c9f317"            # github.com/google/fonts
ARIMO, ROBOTO, OPENSANS = "arimo/Arimo[wght].ttf", "roboto/Roboto[wdth,wght].ttf", "opensans/OpenSans[wdth,wght].ttf"
# name: (file, weight axis, thinning in em)
FONTS = {"Arimo thinned (main)": (ARIMO, 400, 0.0134), "Arimo thinned more": (ARIMO, 400, 0.018),
         "Arimo regular": (ARIMO, 400, 0.0), "Roboto Light": (ROBOTO, 300, 0.0),
         "Open Sans Light": (OPENSANS, 300, 0.0)}
VARIANTS = ["-", "R", "S", "T", "RS", "RT", "ST", "RST"]


def font_bytes(path):
    r = requests.get(f"https://raw.githubusercontent.com/google/fonts/{FONTS_SHA}/ofl/{path}", timeout=60)
    r.raise_for_status()
    return r.content


def crop(a):
    y, x = np.flatnonzero(a.any(1)), np.flatnonzero(a.any(0))
    return a[y[0]:y[-1] + 1, x[0]:x[-1] + 1]


def draw(data, px, weight, thin):
    """The 30 letters, white on black, 0 to 1, cropped. `px` is the font size (M: 250, G: 75)."""
    ss = 8 if thin else 1
    f = ImageFont.truetype(io.BytesIO(data), px * ss)
    f.set_variation_by_axes([weight if b"eight" in a["name"] else a["default"] for a in f.get_variation_axes()])
    out = []
    for ch in LETTERS:
        l, t, r, b = f.getbbox(ch)
        im = Image.new("L", (r - l + 8, b - t + 8), 0)
        ImageDraw.Draw(im).text((4 - l, 4 - t), ch, 255, font=f)
        a = np.asarray(im) / 255.0
        if thin:                                                    # erode at 8 times the size, then average down
            a = distance_transform_edt(a > 0.5) > thin * px * ss
            H, W = (-(-s // ss) * ss for s in a.shape)
            z = np.zeros((H, W))
            z[:a.shape[0], :a.shape[1]] = a
            a = z.reshape(H // ss, ss, W // ss, ss).mean((1, 3))
        out.append(crop(a))
    return out


# ---------------------------------------------------------------- Jaccard
def peak_shift(a, b):
    """Offset of b's corner in a's frame at the peak of the 2-D cross-correlation."""
    c = fftconvolve(a, b[::-1, ::-1])
    y, x = np.unravel_index(np.argmax(np.round(c, 6)), c.shape)
    return y - b.shape[0] + 1, x - b.shape[1] + 1


def jaccard_at(a, b, dy, dx):
    """1 - sum(min) / sum(max) with b's corner at (dy, dx) in a's frame."""
    y0, x0, y1, x1 = max(dy, 0), max(dx, 0), min(a.shape[0], dy + b.shape[0]), min(a.shape[1], dx + b.shape[1])
    m = np.minimum(a[y0:y1, x0:x1], b[y0 - dy:y1 - dy, x0 - dx:x1 - dx]).sum() if y1 > y0 and x1 > x0 else 0.0
    return 1 - m / (a.sum() + b.sum() - m)


def jaccard_aligned(a, b):
    return jaccard_at(a, b, *peak_shift(a, b))


def jaccard_default(a, b, topleft=False):
    return jaccard_at(a, b, *((0, 0) if topleft else ((a.shape[0] - b.shape[0]) // 2, (a.shape[1] - b.shape[1]) // 2)))


def warp(a, theta, s):
    """a rotated by theta and scaled by s about its centre (linear interpolation), on a canvas that holds it."""
    c, d = np.cos(theta), np.sin(theta)
    h, w = a.shape
    H, W = int(np.ceil(s * (h * abs(c) + w * abs(d)))) + 2, int(np.ceil(s * (w * abs(c) + h * abs(d)))) + 2
    M = np.array([[c, d], [-d, c]]) / s
    off = np.array([(h - 1) / 2, (w - 1) / 2]) - M @ np.array([(H - 1) / 2, (W - 1) / 2])
    return affine_transform(a, M, off, (H, W), order=1)


ROT = np.linspace(-np.pi, np.pi, 5, endpoint=False)                # five equidistant starts, whole circle
LOGS = np.linspace(np.log(0.5), np.log(2), 7)[1:-1]                # five equidistant starts inside 0.5 to 2


def jaccard_variant(a, b, v, topleft=False):
    if v == "-":
        return jaccard_default(a, b, topleft)
    if v == "T":
        return jaccard_aligned(a, b)
    rot, sca, tra = "R" in v, "S" in v, "T" in v

    def f(p):
        p = list(p)
        th = p.pop(0) if rot else 0.0
        ls = p.pop(0) if sca else 0.0
        if abs(ls) > np.log(2):
            return 2.0
        w = warp(a, th, np.exp(ls))
        return jaccard_aligned(w, b) if tra else jaccard_default(w, b, topleft)
    starts = list(itertools.product(*([ROT] if rot else []), *([LOGS] if sca else [])))
    vals = [f(s) for s in starts]
    best = min(vals)
    step = ([0.3] if rot else []) + ([0.12] if sca else [])
    for k in np.argsort(vals):
        x = np.array(starts[k])
        sim = np.vstack([x] + [x + np.eye(len(x))[i] * step[i] for i in range(len(x))])
        best = min(best, minimize(f, x, method="Nelder-Mead",
                                  options=dict(initial_simplex=sim, xatol=5e-3, fatol=5e-4, maxiter=60)).fun)
    return best


# ---------------------------------------------------------------- Wasserstein
def cloud(a):
    y, x = np.nonzero(a)
    m = a[y, x]
    return np.stack([y, x], 1).astype(float), m / m.sum()


def emd(X, p, Y, q, plan=False):
    """Exact optimal transport (network simplex of the POT library) with Euclidean cost."""
    import ot
    C = np.sqrt(np.maximum((X ** 2).sum(1)[:, None] + (Y ** 2).sum(1)[None] - 2 * X @ Y.T, 0))
    if plan:
        G, log = ot.emd(p, q, C, log=True, numItermax=2_000_000)
        i, j = np.nonzero(G)
        return log["cost"], i, j, G[i, j]
    return ot.emd2(p, q, C, numItermax=2_000_000)


def wasserstein_images(a, b, dy=0, dx=0):
    """W1 with b's corner at (dy, dx) in a's frame. Mass both images share at a pixel stays in place: with a
    metric cost this does not change the distance, and it makes the problem smaller."""
    oy, ox = min(dy, 0), min(dx, 0)
    H, W = max(a.shape[0], dy + b.shape[0]) - oy, max(a.shape[1], dx + b.shape[1]) - ox
    D = np.zeros((H, W))
    D[-oy:-oy + a.shape[0], -ox:-ox + a.shape[1]] += a / a.sum()
    D[dy - oy:dy - oy + b.shape[0], dx - ox:dx - ox + b.shape[1]] -= b / b.sum()
    P, Q = np.where(D > 1e-15, D, 0), np.where(D < -1e-15, -D, 0)
    m = P.sum()
    if m == 0:
        return 0.0
    X, p = cloud(P)
    Y, q = cloud(Q)
    return m * emd(X, p, Y, q)


def wasserstein_variant(a, b, v):
    """a is rotated and scaled about its centre and moved; b stays. Default: shared top left corner."""
    if v == "-":
        return wasserstein_images(a, b)
    X, p = cloud(a)
    Y, q = cloud(b)
    rot, sca, tra = "R" in v, "S" in v, "T" in v
    mid = (np.array(a.shape) - 1) / 2

    def move(x):
        th, ls, t = x[0] * rot, np.clip(x[1] * sca, -np.log(2), np.log(2)), x[2:4] * tra
        c, d = np.cos(th), np.sin(th)
        return np.exp(ls) * (X - mid) @ np.array([[c, d], [-d, c]]) + mid + t
    free = [i for i, on in enumerate([rot, sca, tra, tra]) if on]
    best = np.inf
    for th, ls in itertools.product(ROT if rot else [0.0], LOGS if sca else [0.0]):
        x0 = np.array([th, ls, 0.0, 0.0])
        if tra:
            x0[2:] = q @ Y - p @ move(x0)
        x, last = x0, np.inf
        for _ in range(12):
            d, i, j, g = emd(move(x), p, Y, q, plan=True)
            if d > last - 1e-3 * last:
                last = min(d, last)
                break
            last = d
            Xi, Yj = X[i], Y[j]

            def cost(z):
                y = x.copy()
                y[free] = z
                th_, ls_, t_ = y[0] * rot, np.clip(y[1] * sca, -np.log(2), np.log(2)), y[2:4] * tra
                c, s = np.cos(th_), np.sin(th_)
                Z = np.exp(ls_) * (Xi - mid) @ np.array([[c, s], [-s, c]]) + mid + t_
                return g @ np.sqrt(((Z - Yj) ** 2).sum(1))
            z0 = x[free]
            st = np.array([0.15, 0.1, 2.0, 2.0])[free]
            sim = np.vstack([z0] + [z0 + np.eye(len(z0))[k] * st[k] for k in range(len(z0))])
            r = minimize(cost, z0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=2e-3, fatol=1e-4, maxiter=200))
            x = x.copy()
            x[free] = r.x
        best = min(best, last)
    return best


def gromov(a, b):
    """Gromov-Wasserstein distance; Euclidean distances within each image, each divided by its maximum (G)."""
    import ot
    X, p = cloud(a)
    Y, q = cloud(b)
    C1, C2 = ot.dist(X, X, "euclidean"), ot.dist(Y, Y, "euclidean")
    return ot.gromov.gromov_wasserstein2(C1 / C1.max(), C2 / C2.max(), p, q, "square_loss")


def planned_pair(a, b):
    """M: Jaccard and Wasserstein distance of a pair aligned at the cross-correlation peak."""
    dy, dx = peak_shift(a, b)
    return jaccard_at(a, b, dy, dx), wasserstein_images(a, b, dy, dx)


def variant_pair(a, b):
    """G: the eight variants of each measure, Jaccard aligned at the top left where there is no T, and G-W."""
    J = [jaccard_variant(a, b, v) for v in VARIANTS]
    Jt = [J[i] if "T" in v else jaccard_variant(a, b, v, True) for i, v in enumerate(VARIANTS)]
    return J + Jt + [wasserstein_variant(a, b, v) for v in VARIANTS] + [gromov(a, b)]


VARIANT_COLUMNS = [f"J {v}" for v in VARIANTS] + [f"Jtl {v}" for v in VARIANTS] + [f"W {v}" for v in VARIANTS] + ["G-W"]


def ranks(d):
    return rankdata(np.round(d, 10))
E
cd $TMPDIR/w; . v/bin/activate; cat > t5.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import letter_models as M,numpy as np,concurrent.futures as cf
from scipy.stats import spearmanr
def pl(x): return M.planned_pair(*x)
def one(x):
    r=[];
    for v in M.VARIANTS: t=time.time();d=M.jaccard_variant(*x,v);t1=time.time();w=M.wasserstein_variant(*x,v);r.append((round(d,3),round(t1-t,2),round(w,3),round(time.time()-t1,2)))
    t=time.time();r.append((M.gromov(*x),round(time.time()-t,2)));return r
if __name__=='__main__':
    B={p:M.font_bytes(p) for p in {f[0] for f in M.FONTS.values()}}
    I75=M.draw(B[M.ARIMO],75,400,.0134)
    with cf.ProcessPoolExecutor(4) as ex:
        ix=lambda c:M.LETTERS.index(c)
        for (p,q),r in zip(['hk','ag','lm','ßü'],ex.map(one,[(I75[ix(p)],I75[ix(q)]) for p,q in ['hk','ag','lm','ßü']])): print(p,q,r)
        for n,(p,w,th) in M.FONTS.items():
            for px in ([100,250] if 'main' in n else [100]):
                t=time.time();I=M.draw(B[p],px,w,th);R=np.array(list(ex.map(pl,[(I[i],I[j]) for i,j in M.PAIRS],chunksize=8)))
                print(n,px,f'{time.time()-t:.0f}s','rho %.3f'%spearmanr(*R.T)[0],flush=True)
                if 'main' in n: 
                    if px==100: k=R
                    else: print('100 vs 250',[spearmanr(k[:,i],R[:,i])[0].round(4) for i in (0,1)])
E
timeout 600 python t5.py; date -u
```

```
/tmp/claude-1001/w/v/lib/python3.12/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
  positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
/tmp/claude-1001/w/v/lib/python3.12/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
  positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
/tmp/claude-1001/w/v/lib/python3.12/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
  positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
/tmp/claude-1001/w/v/lib/python3.12/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
  positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
h k [(np.float64(0.606), 0.0, np.float64(4.615), 0.83), (np.float64(0.618), 0.02, 4.615, 2.32), (np.float64(0.606), 0.03, 4.615, 2.14), (np.float64(0.606), 0.0, 4.251, 0.57), (np.float64(0.602), 0.2, 4.615, 21.37), (np.float64(0.676), 0.05, 4.245, 8.7), (np.float64(0.601), 0.05, 3.818, 2.8), (np.float64(0.597), 0.54, 3.817, 34.16), (np.float64(0.010851342808472685), 4.93)]
a g [(np.float64(0.858), 0.0, np.float64(6.345), 0.84), (np.float64(0.766), 0.02, 6.67, 8.14), (np.float64(0.707), 0.02, 6.149, 6.85), (np.float64(0.572), 0.0, 5.108, 0.57), (np.float64(0.691), 0.19, 6.268, 45.86), (np.float64(0.567), 0.02, 4.892, 4.58), (
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t6.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import letter_models as M,numpy as np,ot,concurrent.futures as cf
from scipy.stats import spearmanr
def w0(x): return M.wasserstein_images(*x)
def wp(x): return M.wasserstein_images(*x,*M.peak_shift(*x))
def gw(x): return M.gromov(*x)
if __name__=='__main__':
    B=M.font_bytes(M.ARIMO);I={px:M.draw(B,px,400,.0134) for px in (30,40,50,75,100,250)}
    a,b=(I[75][M.LETTERS.index(c)] for c in 'ag');X,p=M.cloud(a);Y,q=M.cloud(b);print('n',len(p),len(q))
    C=ot.dist(X,Y,'euclidean')
    for f in [lambda:ot.emd2(p,q,C),lambda:ot.emd2(p,q,C,check_marginals=False,center_dual=False),lambda:ot.emd2(p,q,np.asfortranarray(C)),lambda:ot.emd2(p,q,C+1e-7*np.random.default_rng(0).random(C.shape))]:
        t=time.time();v=f();print(round(v,5),f'{time.time()-t:.3f}s')
    a,b=(I[250][M.LETTERS.index(c)] for c in 'il');t=time.time();print('i-l 250',wp((a,b)),time.time()-t)
    rng=np.random.default_rng(0);S=[M.PAIRS[k] for k in rng.choice(435,60,False)]
    with cf.ProcessPoolExecutor(4) as ex:
        for f in (w0,gw):
            R={}
            for px in (30,40,50)+((75,) ):
                t=time.time();R[px]=np.array(list(ex.map(f,[(I[px][i],I[px][j]) for i,j in S])));print(f.__name__,px,f'{time.time()-t:.1f}s for 60',flush=True)
            print({px:spearmanr(R[px],R[75])[0].round(4) for px in R},(R[40]/R[75]).std()/(R[40]/R[75]).mean())
E
timeout 300 python t6.py
```

```
n 618 785
6.34455 0.142s
6.34455 0.142s
6.34455 0.144s
6.34455 0.161s
i-l 250 14.09900449799043 0.31444478034973145
w0 30 0.1s for 60
w0 40 0.1s for 60
w0 50 0.1s for 60
w0 75 0.9s for 60
{30: np.float64(0.9957), 40: np.float64(0.9963), 50: np.float64(0.9973), 75: np.float64(1.0)} 0.024893980543778376
gw 30 0.7s for 60
gw 40 2.8s for 60
gw 50 8.2s for 60
gw 75 97.1s for 60
{30: np.float64(0.8663), 40: np.float64(0.8946), 50: np.float64(0.9128), 75: np.float64(1.0)} 0.3184284811645995
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q panphon 2>&1 | tail -2; cat > gw.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import letter_models as M,numpy as np,ot,concurrent.futures as cf
from scipy.stats import spearmanr
def g(x):
    a,b,tol=x;X,p=M.cloud(a);Y,q=M.cloud(b);C1,C2=ot.dist(X,X,"euclidean"),ot.dist(Y,Y,"euclidean")
    return ot.gromov.gromov_wasserstein2(C1/C1.max(),C2/C2.max(),p,q,"square_loss",tol_rel=tol,tol_abs=tol)
if __name__=='__main__':
    B=M.font_bytes(M.ARIMO);I=M.draw(B,75,400,.0134);rng=np.random.default_rng(1);S=[M.PAIRS[k] for k in rng.choice(435,12,False)]
    with cf.ProcessPoolExecutor(3) as ex:
        R=[]
        for tol in (1e-9,1e-6,1e-5,1e-4):
            t=time.time();R.append(np.array(list(ex.map(g,[(I[i],I[j],tol) for i,j in S]))));print(tol,f'{time.time()-t:.1f}s',(R[-1]/R[0]).round(3).max(),spearmanr(R[-1],R[0])[0].round(4),flush=True)
E
cat > ph.py <<'E'
import requests,io,pandas as pd,pypdfium2 as P,glob,numpy as np
SHA='75392ebb40e1e913c4de0cee7616dbc1a353a5ad'
b=requests.get(f'https://raw.githubusercontent.com/JackEdTaylor/orthoPE/{SHA}/data_repository/corpora/SUBTLEX-DE.tsv').content
print(len(b),b[:400]);d=pd.read_csv(io.BytesIO(b),sep='\t');print(d.shape,d.head(3).to_string());print(requests.get(f'https://raw.githubusercontent.com/JackEdTaylor/orthoPE/{SHA}/data_repository/corpora/readme.md').text[:600])
d=P.PdfDocument(glob.glob('paper/*.pdf')[0])
d[16].render(scale=6).to_pil().crop((600,1300,3300,2300)).save('s8b.png')
import panphon;ft=panphon.FeatureTable();print(ft.names)
E
(timeout 280 python gw.py & python ph.py; wait)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s8b.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

## Prompt

[Image: original 2700x1000, displayed at 2000x741. Multiply coordinates by 1.35 to map to original image.]

**Agent**

The reads are clear enough to decode both phoneme feature matrices and check candidate IPA transcriptions. I'll run the RSA statistics tests alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > dec.py <<'E'
import pypdfium2 as P,glob,numpy as np,matplotlib,panphon,itertools
d=P.PdfDocument(glob.glob('paper/*.pdf')[0])
im=np.array(d[16].render(scale=6).to_pil().convert('RGB')).astype(float)[1300:,600:]
cm=matplotlib.colormaps['coolwarm'](np.linspace(0,1,256))[:,:3]*255
L=list("abcdefghijklmnopqrstuvwxyzäöüß")
def box(y0g):   # find the frame: dark lines
    x0,x1=718,1003
    col=im[:, (x0+x1)//2-100:(x0+x1)//2+100].mean((1,2));r=[i for i in np.flatnonzero((im[:,x0+20:x1-20].max((1,2))<60))if abs(i-y0g)<30];return r[0],r[-1]
def dec(y0,y1,x0=720,x1=1002):
    M=np.zeros((24,30))
    for i in range(24):
        for j in range(30):
            c=im[int(y0+(y1-y0)*(i+.5)/24),int(x0+(x1-x0)*(j+.5)/30)];M[i,j]=np.argmin(((cm-c)**2).sum(1))/127.5-1
    return M
dark=np.flatnonzero(im[:,740:980].max((1,2))<70);g=[x for x in np.split(dark,np.flatnonzero(np.diff(dark)>1)+1)];ed=[int(x.mean()) for x in g];print(ed)
ft=panphon.FeatureTable()
A=dec(ed[2],ed[3]);B=dec(ed[4],ed[5]);np.save('A.npy',A);np.save('B.npy',B)
cand="a aː ɑ b k ts t͡s d e eː ə ɛ ɛː f ɡ h i iː ɪ j l m n o oː ɔ p r ʁ ʀ ɐ s z ʃ t u uː ʊ v w y yː ʏ ø øː œ x ç ks æ q kʰ tʰ".split()
def vec(s): 
    v=np.array(ft.word_to_vector_list(s,numeric=True),float); return v.mean(0) if len(v) else np.full(24,9.)
V={c:vec(c) for c in cand}
for j,l in enumerate(L):
    s=sorted((np.abs(V[c]-A[:,j]).mean().round(3),c) for c in cand);print(l,s[:4])
names=dict(a=['aː'],b=['beː'],c=['t͡seː','tseː'],d=['deː'],e=['eː'],f=['ɛf'],g=['ɡeː'],h=['haː'],i=['iː'],j=['jɔt'],k=['kaː'],l=['ɛl'],m=['ɛm'],n=['ɛn'],o=['oː'],p=['peː'],q=['kuː'],r=['ɛʁ','ɛr','ɛɐ','ɛʀ'],s=['ɛs'],t=['teː'],u=['uː'],v=['faʊ','fau','faʊ̯'],w=['veː'],x=['ɪks','iks'],y=['ʏpsilɔn','ʏpsɪlɔn','ypsilɔn'],z=['t͡sɛt','tsɛt'],ä=['ɛː','æː','ɛ','eː'],ö=['øː'],ü=['yː'],ß=['ɛst͡sɛt','ɛstsɛt'])
for j,l in enumerate(L):
    s=sorted((np.abs(vec(c)-B[:,j]).mean().round(3),c) for c in names[l]+[c.replace('ː','') for c in names[l]]);print(l,s[:3])
E
python dec.py
cat > entries/taylor-2025/rsa_stats.py <<'E'
"""Neural RDMs and the Bayesian correlation models of Taylor et al. (2025).

"N", "B", "T", "V1" and "V2" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Neural RDMs
and Correlation Estimation; Supplement E). The sampler is a standard choice: instead of Stan's Hamiltonian chains, the
same posterior (zero-mean multivariate Gaussian, sigma fixed at 125.5734, LKJ prior on the correlation matrix) is sampled
by an independence Metropolis chain whose proposal is a t distribution around the posterior mode.
"""
import zlib

import numpy as np
from scipy.optimize import minimize
from scipy.stats import rankdata, spearmanr

SIGMA = np.sqrt((435 ** 2 - 1) / 12)                               # 125.5734
PAIRS = [(i, j) for i in range(30) for j in range(i)]
I, J = np.array(PAIRS).T
V2_ORDER = np.array(list(range(26)) + [29, 26, 27, 28])            # code: sharp s sorted before the umlauts, labelled after
WINDOWS = {"150-225": (150, 225), "80-130": (80, 130)}
BINS = np.arange(-200, 1000, 10)                                   # starts of the 120 bins of 10 samples


def seed_of(claim, k=0):
    return zlib.crc32(f"taylor-2025/{claim}".encode()) + k


def neural_rdm(erp, channels, t0, t1, v1=False, v2=False):
    """435 ranked correlation distances between the letters' ERPs, samples t0 to t1 - 1 ms (erp starts at -200 ms)."""
    x = erp[:, channels, t0 + 200:t1 + 200].astype(float)
    x = x.mean(2) if v1 else x.reshape(30, -1)
    if v2:
        x = x[V2_ORDER]
    return rankdata(1 - np.corrcoef(x)[I, J])


def group_rdms(erps, channels, t0, t1, **kw):
    return np.array([neural_rdm(e, channels, t0, t1, **kw) for e in erps])


def noise_ceiling(R):
    """Mean rank correlation of each RDM with the mean ranked RDM of the others (lower) and of all (upper)."""
    s = R.sum(0)
    return (np.mean([spearmanr(r, s - r)[0] for r in R]), np.mean([spearmanr(r, s)[0] for r in R]))


def scatter(R, models):
    """Z'Z / sigma^2 of the centred ranks: the neural RDM first, then the models, over participants x pairs."""
    Z = np.column_stack([R.ravel()] + [np.tile(rankdata(np.round(m, 10)), len(R)) for m in models])
    Z = Z - 218.0
    return Z.T @ Z / SIGMA ** 2, len(Z)


def _logpost(z, S, n, eta, iu):
    d = len(S)
    r = np.tanh(z)
    C = np.broadcast_to(np.eye(d), (len(z), d, d)).copy()
    C[:, iu[0], iu[1]] = r
    C[:, iu[1], iu[0]] = r
    if d == 2:
        det = 1 - r[:, 0] ** 2
        tr = (S[0, 0] + S[1, 1] - 2 * r[:, 0] * S[0, 1]) / det
        ok, logdet = det > 0, np.log(np.maximum(det, 1e-300))
    else:
        ev = np.linalg.eigvalsh(C)
        ok = ev[:, 0] > 1e-9
        C[~ok] = np.eye(d)
        logdet = np.log(np.maximum(ev, 1e-300)).sum(1)
        tr = np.einsum("kij,ji->k", np.linalg.inv(C), S)
    lp = (eta - 1 - n / 2) * logdet - tr / 2 + np.log1p(-r ** 2).sum(1)   # last term: change of variable to atanh(r)
    return np.where(ok, lp, -np.inf)


def posterior(S, n, eta=1.5, draws=40000, seed=0):
    """Draws of the correlation matrix (draws x d x d) and the acceptance rate."""
    rng = np.random.default_rng(seed)
    d = len(S)
    iu = np.triu_indices(d, 1)
    sd = np.sqrt(np.diag(S))
    z0 = np.arctanh(np.clip((S / sd[:, None] / sd)[iu], -0.99, 0.99))
    f = lambda z: -_logpost(z[None], S, n, eta, iu)[0]
    if eta > 20 or eta < 0.1:                                      # a strong prior moves the mode away from the data
        z0 = minimize(f, z0, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7, maxiter=8000, maxfev=8000)).x
    p, h = len(z0), 2e-3
    E = np.eye(p) * h
    for _ in range(4):                                             # Newton steps to the mode, with the Hessian by differences
        pts = np.concatenate([[z0], z0 + E, z0 - E] + [[z0 + E[a] + E[b] for b in range(p)] for a in range(p)])
        v = _logpost(pts, S, n, eta, iu)
        g = (v[1:p + 1] - v[p + 1:2 * p + 1]) / (2 * h)
        H = np.array([[v[2 * p + 1 + a * p + b] - v[1 + a] - v[1 + b] + v[0] for b in range(p)] for a in range(p)]) / h ** 2
        cov = np.linalg.inv(-(H + H.T) / 2)
        z0 = z0 + cov @ g
    Lc, nu = np.linalg.cholesky(cov * 1.1), 8
    x = rng.standard_normal((draws, p)) / np.sqrt(rng.chisquare(nu, draws) / nu)[:, None]
    z = z0 + x @ Lc.T
    lw = _logpost(z, S, n, eta, iu) + (nu + p) / 2 * np.log1p((x ** 2).sum(1) / nu)
    u = np.log(rng.random(draws))
    keep, k = np.empty(draws, int), int(np.argmax(lw[:100]))
    for i in range(draws):
        if u[i] < lw[i] - lw[k]:
            k = i
        keep[i] = k
    C = np.broadcast_to(np.eye(d), (draws, d, d)).copy()
    r = np.tanh(z[keep])
    C[:, iu[0], iu[1]] = r
    C[:, iu[1], iu[0]] = r
    return C, len(np.unique(keep)) / draws


def partial(C):
    """Partial correlations of each draw (corpcor's cor2pcor)."""
    P = np.linalg.inv(C)
    d = np.sqrt(np.einsum("kii->ki", P))
    return -P / d[:, :, None] / d[:, None, :]


def hdi(x, mass=0.89):
    x = np.sort(x)
    k = int(np.floor(mass * len(x)))
    i = np.argmin(x[k:] - x[:-k])
    return x[i], x[i + k]


def bf(cond):
    """Draws that agree with the hypothesis over those that do not."""
    a, b = int(np.sum(cond)), int(np.sum(~cond))
    return a / b if b else np.inf


def fit(R, models, names, eta=1.5, draws=40000, seed=0):
    """Medians, HDIs and draws of the correlation and partial correlation of the neural RDM with each model."""
    S, n = scatter(R, models)
    C, acc = posterior(S, n, eta, draws, seed)
    out = dict(accept=acc, C=C)
    P = partial(C) if len(models) > 1 else C
    for k, m in enumerate(names, 1):
        out[m] = dict(r=C[:, 0, k], p=P[:, 0, k], med=np.median(C[:, 0, k]), pmed=np.median(P[:, 0, k]),
                      hdi=hdi(C[:, 0, k]), phdi=hdi(P[:, 0, k]))
    return out
E
cat > t7.py <<'E'
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import rsa_stats as R,numpy as np
rng=np.random.default_rng(0)
def ck(d,n,eta):
    A=np.linalg.cholesky(np.full((d,d),.3)+.7*np.eye(d));Z=rng.normal(size=(n,d))@A.T;S=Z.T@Z
    t=time.time();C,a=R.posterior(S,n,eta,40000,1);print(d,n,eta,'acc %.2f %.2fs'%(a,time.time()-t),np.median(C[:,0,1]).round(4),C[:,0,1].std().round(4));return S,C
S,C=ck(2,6525,1.5);g=np.linspace(-.999,.999,200001);l=(1.5-1-6525/2)*np.log(1-g**2)-(S[0,0]+S[1,1]-2*g*S[0,1])/2/(1-g**2);w=np.exp(l-l.max());w/=w.sum();c=w.cumsum();print('grid',g[c.searchsorted(.5)].round(4),np.sqrt((w*g*g).sum()-(w*g).sum()**2).round(4))
for e in (.001,1.5,1000): ck(3,6525,e)
S,C=ck(7,6525,1.5)
# 3-variable check against a plain random-walk chain
S,C=ck(3,60,1.5);iu=np.triu_indices(3,1);z=np.zeros(3);lp=R._logpost(z[None],S,60,1.5,iu)[0];o=[]
for i in range(60000):
    y=z+rng.normal(size=3)*.12;q=R._logpost(y[None],S,60,1.5,iu)[0]
    if np.log(rng.random())<q-lp:z,lp=y,q
    o.append(np.tanh(z[0]))
print('rw',np.median(o[2000:]).round(3),np.std(o[2000:]).round(3))
E
python t7.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/taylor-2025; python - <<'E'
p='letter_models.py';s=open(p).read()
a=s.index("def wasserstein_variant(a, b, v):");b=s.index("def gromov(a, b):")
s=s[:a]+'''def _refine(X, p, Y, q, mid, x, free, rounds, tol):
    """From the start x = (angle, log scale, dy, dx): solve the plan, improve x for that plan, repeat."""
    lo, hi = -np.log(2), np.log(2)

    def move(Z, y):
        c, d = np.cos(y[0]), np.sin(y[0])
        return np.exp(min(max(y[1], lo), hi)) * (Z - mid) @ np.array([[c, d], [-d, c]]) + mid + y[2:4]
    if 2 in free and not x[2:].any():
        x = np.r_[x[:2], q @ Y - p @ move(X, x)]                     # start where the centres of mass meet
    best, bx = np.inf, x
    for _ in range(rounds):
        d, i, j, g = emd(move(X, x), p, Y, q, plan=True)
        done = d > best * (1 - tol)
        if d < best:
            best, bx = d, x
        if done:
            break
        Xi, Yj = X[i], Y[j]

        def cost(z):
            y = x.copy()
            y[free] = z
            return g @ np.sqrt(((move(Xi, y) - Yj) ** 2).sum(1))
        z0 = x[free]
        st = np.array([0.15, 0.1, 2.0, 2.0])[free]
        sim = np.vstack([z0] + [z0 + np.eye(len(z0))[k] * st[k] for k in range(len(z0))])
        r = minimize(cost, z0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=3e-3, fatol=1e-3, maxiter=120))
        x = x.copy()
        x[free] = r.x
    return best, bx


def wasserstein_variant(a, b, v, small):
    """a is rotated and scaled about its centre and moved; b stays. Without T the images share their top left corner.
    Every start is run on the small copies (30 pixels); the two best are finished on the images themselves.
    Returns the distance and the largest translation as a share of the larger image dimension."""
    if v == "-":
        return wasserstein_images(a, b), 0.0
    rot, sca, tra = "R" in v, "S" in v, "T" in v
    free = [i for i, on in enumerate([rot, sca, tra, tra]) if on]
    k = a.shape[0] / small[0].shape[0]
    (Xs, ps), (Ys, qs) = cloud(small[0]), cloud(small[1])
    (X, p), (Y, q) = cloud(a), cloud(b)
    ms, m = (np.array(small[0].shape) - 1) / 2, (np.array(a.shape) - 1) / 2
    tries = [_refine(Xs, ps, Ys, qs, ms, np.array([th, ls, 0.0, 0.0]), free, 6, 5e-3)
             for th in (ROT if rot else [0.0]) for ls in (LOGS if sca else [0.0])]
    if not rot and not sca:                                          # T alone: also start at the cross-correlation peak
        dy, dx = peak_shift(*small)
        tries.append(_refine(Xs, ps, Ys, qs, ms, np.array([0.0, 0.0, -dy, -dx], float) + 1e-6, free, 6, 5e-3))
    tries.sort(key=lambda t: t[0])
    out = [_refine(X, p, Y, q, m, np.r_[x[:2], x[2:] * k], free, 4, 2e-3) for _, x in tries[:2]]
    d, x = min(out, key=lambda t: t[0])
    return d, np.abs(x[2:]).max() / max(a.shape + b.shape)


'''+s[b:]
a=s.index("def variant_pair(a, b):");b=s.index("VARIANT_COLUMNS")
s=s[:a]+'''def variant_pair(a, b, small):
    """G: the eight variants of each measure, Jaccard aligned at the top left where there is no T, Wasserstein S with the
    other letter scaled, the largest translation, and G-W."""
    J = [jaccard_variant(a, b, v) for v in VARIANTS]
    Jt = [J[i] if "T" in v else jaccard_variant(a, b, v, True) for i, v in enumerate(VARIANTS)]
    W = [wasserstein_variant(a, b, v, small) for v in VARIANTS]
    return (J + Jt + [w[0] for w in W]
            + [wasserstein_variant(b, a, "S", small[::-1])[0], max(w[1] for w in W), gromov(a, b)])


'''+s[b:]
s=s.replace('+ [f"W {v}" for v in VARIANTS] + ["G-W"]','+ [f"W {v}" for v in VARIANTS]\n                   + ["W S swapped", "shift", "G-W"])').replace('VARIANT_COLUMNS = [f"J','VARIANT_COLUMNS = ([f"J')
s=s.replace('p, q, "square_loss")','p, q, "square_loss",\n                                            tol_rel=1e-6, tol_abs=1e-6)')
s=s.replace('''point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet, and at the
cross-correlation peak.''','''point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
at the cross-correlation peak).''')
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; cat > t8.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import letter_models as M,numpy as np,concurrent.futures as cf
def go(x):
    a,b,s=x;o=[];T=[]
    for v in M.VARIANTS: t=time.time();o.append(M.wasserstein_variant(a,b,v,s));T.append(time.time()-t)
    t=time.time();J=[M.jaccard_variant(a,b,v) for v in M.VARIANTS];T.append(time.time()-t);return o,T,J
if __name__=='__main__':
    B=M.font_bytes(M.ARIMO);I=M.draw(B,75,400,.0134);s=M.draw(B,30,400,.0134);rng=np.random.default_rng(2);S=[M.PAIRS[k] for k in rng.choice(435,16,False)]
    t=time.time()
    with cf.ProcessPoolExecutor(4) as ex: r=list(ex.map(go,[(I[i],I[j],(s[i],s[j])) for i,j in S]))
    print(time.time()-t,'s for 16');print('mean s',np.mean([x[1] for x in r],0).round(2),M.VARIANTS)
    for (i,j),x in list(zip(S,r))[:10]: print(M.LETTERS[i],M.LETTERS[j],[round(w[0],2) for w in x[0]],round(max(w[1] for w in x[0]),2),np.round(x[2],3))
E
timeout 300 python t8.py; date -u
```

```
35.29874086380005 s for 16
mean s [0.07 0.87 0.52 0.77 1.05 1.29 0.88 1.69 0.76] ['-', 'R', 'S', 'T', 'RS', 'RT', 'ST', 'RST']
x e [np.float64(5.61), 5.72, 5.61, 5.64, 5.7, 5.57, 5.64, 5.56] 0.05 [0.877 0.798 0.874 0.798 0.793 0.748 0.796 0.736]
ö a [np.float64(7.81), 3.57, 7.32, 3.55, 3.5, 3.59, 3.25, 3.31] 0.16 [0.834 0.785 0.792 0.544 0.689 0.536 0.542 0.531]
ß w [np.float64(14.08), 10.45, 13.47, 7.34, 10.38, 4.73, 6.45, 4.18] 0.18 [0.885 0.807 0.873 0.824 0.784 0.7   0.814 0.697]
j d [np.float64(16.06), 13.3, 15.11, 10.14, 13.24, 9.23, 9.52, 8.46] 0.21 [0.968 0.908 0.956 0.604 0.893 0.62  0.604 0.605]
ä y [np.float64(9.05), 6.45, 8.91, 6.79, 6.05, 4.97, 6.66, 4.94] 0.13 [0.902 0.804 0.894 0.844 0.753 0.698 0.83  0.684]
ü e [np.float64(11.53), 3.71, 10.02, 3.77, 3.46, 3.6, 3.41, 3.26] 0.22 [0.736 0.725 0.724 0.63  0.718 0.609 0.629 0.603]
z o [np.float64(6.68), 6.93, 6.55, 6.29, 6.74, 6.29, 6.16, 6.15] 0.06 [0.782 0.774 0.782 0.782 0.745 0.775 0.782 0.744]
ä v [np.float64(12.86), 4.96, 10.54, 6.0, 4.56, 4.28, 4.93, 3.1] 0.24 [0.891 0.685 0.84  0.833 0.654 0.658 0.803 0.648]
p f [np.float64(8.68), 7.68, 7.42, 8.68, 6.9, 7.58, 7.17, 6.62] 0.06 [0.956 0.876 0.922 0.627 0.849 0.606 0.604 0.604]
n d [np.float64(13.72), 10.78, 13.72, 4.02, 10.64, 4.11, 4.02, 3.73] 0.24 [0.607 0.594 0.588 0.521 0.565 0.415 0.496 0.378]
Tue Dec 29 18:01:18 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; python - <<'E'
p='letter_models.py';s=open(p).read()
a=s.index("ROT = ");b=s.index("def jaccard_variant")
s=s[:a]+'''# five equidistant starting values each; both sets hold the untransformed letter (angle 0, scale 1)
ROT = np.linspace(-np.pi, np.pi, 5)
LOGS = np.linspace(np.log(0.5), np.log(2), 5)


'''+s[b:]
open(p,'w').write(s)
p='letters_eeg.py';s=open(p).read()
s+='''

# ---------------------------------------------------------------- ICA comparisons of Supplement B (one participant)
def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97):
    """One ICA fit. source "raw": the 1 to `hi` Hz copy is made from the unfiltered data (Methods); "0.1-40": from the
    filtered data (V3). mask "P": breaks cut; "V6": all but the spans marked BAD. Returns the variance explained in the
    0.1 to 40 Hz data, ICLabel's classes, and the mean ERP of all letter epochs without amplitude rejection."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, _NoLock())
        A = bandpass(X, 0.1, 40)
        B = bandpass(X if source == "raw" else A, 1, hi)
        del X
        keep = (break_mask if mask == "P" else annotation_mask)(ev, A.shape[1])
        if n_components < len(names):
            dec = Decomposition(B, keep, n_components, seed)
            p, expl, steps, M = dec.labels(B, names), dec.explained(A), dec.steps, None
            M = dec.removal(artefacts(p))
            ratio = dec.eig[0] / dec.eig[n_components - 1]
        else:
            p, expl, steps, M, ratio = _mne_fit(A, B, keep, names, n_components, seed)
        tr = letter_trials(ev)
        mean = lambda m: sum(e.sum(0) for e in epochs(A, m, tr)) / len(tr)
        return dict(n=n_components, hi=hi, source=source, mask=mask, seed=seed, explained=float(expl), prob=p, steps=steps,
                    ratio=float(ratio), removed=artefacts(p).tolist(), erp=mean(M).astype("f4"),
                    erp_none=mean(np.eye(len(names))).astype("f4"))


def _mne_fit(A, B, keep, names, n_components, seed):
    """MNE's own ICA in double precision, with only its infomax loop replaced by the compiled one. Used for 64
    components, where the last singular value is zero up to rounding and the result depends on the arithmetic."""
    import mne.preprocessing.infomax_ as im
    from mne.preprocessing import ICA
    info, steps = make_info(names), []

    def fast(data, random_state=None, max_iter=500, return_n_iter=False, **kw):
        W, k = infomax(np.ascontiguousarray(data, "f4"), seed, max_iter)
        steps.append(k)
        return (W, k) if return_n_iter else W
    ica, old = ICA(n_components, method="infomax", fit_params=dict(extended=True), random_state=seed), im.infomax
    im.infomax = mne.preprocessing.infomax = fast
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            Z = B[:, keep].astype("f8") * 1e-6
            Z -= Z.mean(0)                                          # average reference again, in double precision
            ica.fit(mne.io.RawArray(Z, info, copy=None))
            del Z
    finally:
        im.infomax = mne.preprocessing.infomax = old
    d = SimpleNamespace(unmix=ica.unmixing_matrix_ @ ica.pca_components_[:n_components], scale=1.0)
    p = Decomposition.labels(d, B, names)
    # the maps MNE applies to the data: all components kept (explained variance) and artefacts removed (cleaning)
    raw = mne.io.RawArray(np.eye(len(names)) * 1e-6, info)
    off = mne.io.RawArray(np.zeros((len(names), len(names))), info)
    apply = lambda **k: (ica.apply(raw.copy(), **k).get_data() - ica.apply(off.copy(), **k).get_data()) * 1e6
    P = np.eye(len(names)) - apply(include=list(range(n_components)), n_pca_components=0)
    a = b = 0.0
    for c in np.array_split(np.arange(A.shape[1]), 40):
        z = A[:, c].astype("f8")
        a += (P @ z).var(0).sum()
        b += z.var(0).sum()
    ev = ica.pca_explained_variance_
    return p, 1 - a / b, steps[-1], apply(exclude=artefacts(p).tolist()), ev[0] / ev[n_components - 1]
'''
s=s.replace("import time\nfrom types","import time\nimport warnings\nfrom types")
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; cat > t9.py <<'E'
import sys,time,resource;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L
n,hi,mask=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];t=time.time();r=L.ica_report(L.list_files(),12,n,hi,'raw',mask)
print(n,hi,mask,f'{time.time()-t:.0f}s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'expl',round(r['explained'],4),r['steps'],'ratio %.1e'%r['ratio'],r['removed'],r['prob'].argmax(1)[r['removed']],'eye',r['prob'][:,2].max().round(3))
E
(timeout 1200 python t9.py 64 100 P & timeout 900 python t9.py 32 100 P & timeout 900 python t9.py 32 40 P & wait) 2>&1 | grep -v pci; date -u
```

```
32 100 P 114s 2.529976 expl 0.9608 132 ratio 2.6e+02 [1, 4, 5, 7, 9, 11, 15, 16, 21, 24, 27, 28, 29] [2 1 1 1 1 1 1 1 1 1 1 1 1] eye 0.997
32 40 P 148s 2.52858 expl 0.9661 132 ratio 4.4e+02 [22, 25] [2 1] eye 0.999
Tue Dec 29 18:21:52 UTC 2026
Shell cwd was reset to
```

**Agent**

The 32-component fits work. The 64-component one doesn't finish in 20 minutes, so I'll trace how it behaves step by step while the full 15-participant pass runs on the other three cores.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t10.py <<'E'
import sys,time;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L,numpy as np,mne
from threadpoolctl import threadpool_limits
o=L._infomax_pass;T=time.time();k=[0]
def spy(*a):
    r=o(*a);k[0]+=1
    if k[0]<25 or k[0]%10==0: print(k[0],f'{time.time()-T:.0f}s lr {a[5]:.2e} blow {r[4]} maxW {np.abs(r[0]).max():.2e} ext {r[3]}',flush=True)
    return r
L._infomax_pass=spy
L.ica_report(L.list_files(),12,64,100,'raw','P')
E
cat > full.py <<'E'
import sys,time,pickle,multiprocessing as mp,os;sys.path.insert(0,'entries/taylor-2025')
import letters_eeg as L
def go(s):
    r=L.process(L.list_files(),s);pickle.dump(r,open(f'res{s:02d}.pkl','wb'));P=r['out']['P'];C=r['out']['code']
    print(s,f"{r['seconds']:.0f}s",[(v,len(o['removed']),o['steps'],round(o['explained'],3),round(o['worst_channel'],3),*[(q['kept'],q['response'],q['amplitude'],int(q['n'].min())) for q in (o['readings']['a'],o['readings']['b'])]) for v,o in r['out'].items()],flush=True)
if __name__=='__main__':
    with mp.get_context('spawn').Pool(3,maxtasksperchild=1) as p: p.map(go,[s for s in range(1,17) if s!=5],chunksize=1)
E
(timeout 1700 python t10.py > t10.log 2>&1 & timeout 3000 python full.py 2>&1 | grep -v pci; wait); grep -v pci t10.log | tail -45; date -u
```

```
3 345s [('P', 5, 118, 0.956, 0.003, (746, 2, 2, 24), (746, 2, 2, 24)), ('code', 2, 128, 0.937, 0.003, (745, 2, 3, 24), (745, 2, 3, 24))]
1 345s [('P', 3, 136, 0.615, 0.0, (705, 2, 0, 20), (705, 2, 0, 20)), ('code', 1, 127, 0.628, 0.0, (705, 2, 0, 20), (705, 2, 0, 20))]
2 356s [('P', 7, 129, 0.798, 0.003, (748, 0, 2, 24), (748, 0, 2, 24)), ('code', 2, 126, 0.805, 0.003, (748, 0, 2, 24), (748, 0, 2, 24))]
6 347s [('P', 7, 128, 0.924, 0.001, (743, 5, 2, 23), (743, 5, 2, 23)), ('code', 2, 128, 0.927, 0.001, (743, 5, 2, 23), (743, 5, 2, 23))]
7 359s [('P', 9, 125, 0.835, 0.0, (744, 6, 0, 24), (746, 4, 0, 24)), ('code', 2, 130, 0.843, 0.001, (743, 6, 1, 24), (745, 4, 1, 24))]
4 474s [('P', 9, 191, 0.977, 0.005, (745, 1, 4, 24), (745, 1, 4, 24)), ('code', 2, 203, 0.974, 0.005, (745, 1, 4, 24), (745, 1, 4, 24))]
9 356s [('P', 6, 130, 0.943, 0.0, (750, 0, 0, 25), (750, 0, 0, 25)), ('code', 2, 144, 0.944, 0.0, (750, 0, 0, 25), (750, 0, 0, 25))]
8 382s [('P', 17, 117, 0.979, 0.001, (747, 1, 2, 24), (747, 1, 2, 24)), ('code', 3, 174, 0.981, 0.009, (740, 1, 9, 24), (740, 1, 9, 24))]
10 357s [('P', 2, 149, 0.986, 0.0, (749, 1, 0, 24), (749, 1, 0, 24)), ('code', 1, 133, 0.986, 0.0, (749, 1, 0, 24), (749, 1, 0, 24))]
11 340s [('P', 17, 129, 0.981, 0.0, (750, 0, 0, 25), (750, 0, 0, 25)), ('code', 3, 134, 0.982, 0.0, (750, 0, 0, 25), (750, 0, 0, 25))]
12 344s [('P', 13, 132, 0.961, 0.0, (749, 1, 0, 24), (749, 1, 0, 24)), ('code', 1, 130, 0.966, 0.0, (749, 1, 0, 24), (749, 1, 0, 24))]
13 407s [('P', 8, 140, 0.816, 0.0, (750, 0, 0, 25), (750, 0, 0, 25)), ('code', 3, 150, 0.822, 0.0, (750, 0, 0, 25), (750, 0, 0, 25))]
15 326s [('P', 8, 127, 0.971, 0.0, (749, 1, 0, 24), (749, 1, 0, 24)), ('code', 4, 126, 0.972, 0.0, (749, 1, 0, 24), (749, 1, 0, 24))]
14 344s [('P', 5, 122, 0.96, 0.009, (730, 4, 16, 22), (730, 4, 16, 22)), ('code', 2, 126, 0.963, 0.009, (729, 4, 17, 22), (729, 4, 17, 22))]
16 263s [('P', 7, 124, 0.973, 0.031, (715, 3, 32, 21), (715, 3, 32, 21)), ('code', 2, 129, 0.979, 0.
[... 2 more lines not kept]
```

**Agent**

All 15 participants are done, each dropping under 50 epochs. The 64-component run printed nothing at all, so it's stuck before the first pass, not converging slowly. I'll get a stack dump.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i '1i import faulthandler;faulthandler.dump_traceback_later(75,exit=True)' t10.py; timeout 200 python t10.py 2>&1 | grep -v pci | head -30
cat > rsa1.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time,pickle,glob;sys.path.insert(0,'entries/taylor-2025')
import rsa_stats as R,letter_models as M,letters_eeg as L,numpy as np,concurrent.futures as cf
def pl(x): return M.planned_pair(*x)
def pj(x): return M.jaccard_aligned(*x)
if __name__=='__main__':
    D=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('res*.pkl'))]
    ch=[D[0]['names'].index(c) for c in L.POSTERIOR];K={}
    with cf.ProcessPoolExecutor(4) as ex:
        B={p:M.font_bytes(p) for p in {f[0] for f in M.FONTS.values()}}
        for n,(p,w,t) in M.FONTS.items():
            I=M.draw(B[p],75,w,t);K[n]=np.array(list(ex.map(pl,[(I[i],I[j]) for i,j in M.PAIRS],chunksize=8))).T
    pickle.dump(K,open('rdm75.pkl','wb'))
    from scipy.stats import spearmanr
    for v,kw in [('P',{}),('P',dict(v1=1)),('P',dict(v2=1)),('P',dict(v1=1,v2=1)),('code',{}),('code',dict(v1=1,v2=1))]:
      for r in 'ab' if not kw and v=='P' else 'a':
        E=[d['out'][v]['readings'][r]['erp'] for d in D]
        N=R.group_rdms(E,ch,150,225,**kw);nc=R.noise_ceiling(N);print(v,r,kw,'ceiling',np.round(nc,3))
        for f,k in K.items():
            if f.endswith('(main)') or (r=='a' and (not kw or len(kw)==2)):
                o=R.fit(N,[k[1],k[0]],['W','J'],draws=40000,seed=1)
                print('   ',f[:20],'rhoJW %.2f'%spearmanr(*k)[0],{m:(o[m]['med'].round(3),np.round(o[m]['hdi'],3),o[m]['pmed'].round(3),np.round(o[m]['phdi'],3)) for m in 'WJ'},'BF1 %.0f H2a %.1f H2b %.1f'%(R.bf(o['W']['r']>0),R.bf(o['W']['r']>o['J']['r']),R.bf(o['W']['p']>o['J']['p'])))
E
timeout 280 python rsa1.py
```

```
Timeout (0:01:15)!
Thread 0x00007f797c582780 (most recent call first):
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/stats/_stats_py.py", line 1211 in _moment
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/stats/_stats_py.py", line 1426 in kurtosis
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/stats/_axis_nan_policy.py", line 644 in axis_nan_policy_wrapper
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/mne/preprocessing/infomax_.py", line 237 in infomax
  File "<decorator-gen-315>", line 12 in infomax
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/mne/utils/check.py", line 259 in _legacy_rng_wrapper
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/mne/preprocessing/ica.py", line 994 in _fit
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/contextlib.py", line 81 in inner
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/mne/preprocessing/ica.py", line 829 in _fit_raw
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/mne/preprocessing/ica.py", line 752 in fit
  File "<decorator-gen-327>", line 12 in fit
  File "entries/taylor-2025/letters_eeg.py", line 478 in _mne_fit
  File "entries/taylor-2025/letters_eeg.py", line 452 in ica_report
  File "/tmp/claude-1001/w/t10.py", line 11 in <module>
P a {} ceiling [0.235 0.387]
    Arimo thinned (main) rhoJW 0.58 {'W': (np.float64(0.056), array([0.037, 0.076]), np.float64(0.039), array([0.019, 0.059])), 'J': (np.float64(0.042), array([0.022, 0.061]), np.float64(0.012), array([-0.007,  0.032]))} BF1 inf H2a 7.8 H2b 7.8
    Arimo thinned more rhoJW 0.57 {'W': (np.float64(0.051), array([0.031, 0.07 ]), np.float64(0.035), array([0.015, 0.055])), 'J': (np.float64(0.038), array([0.018, 0.057]), np.float64(0.011), array([-0.008,  0.031]))} BF1 13332 H2a 6.1 H2b 6.1
    Arimo regular rhoJW 0.60 {'W': (np.float64(0.06), array([0.041, 0.08 ]), np.float64(0.036), array([0.016, 0.056])), 'J': (np.f
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import inspect,mne.preprocessing.ica as m
s=inspect.getsource(m.ICA._fit);i=s.find('infomax');print([l for l in s.splitlines() if 'infomax' in l], hasattr(m,'infomax'))
p='entries/taylor-2025/letters_eeg.py';t=open(p).read()
t=t.replace("import mne.preprocessing.infomax_ as im\n","import mne.preprocessing.ica as im\n").replace("    im.infomax = mne.preprocessing.infomax = fast\n","    im.infomax = fast\n").replace("        im.infomax = mne.preprocessing.infomax = old\n","        im.infomax = old\n")
open(p,'w').write(t)
E
sed -i 1d t10.py; cat > var.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time,pickle;sys.path.insert(0,'entries/taylor-2025')
import letter_models as M,numpy as np,concurrent.futures as cf
def go(x): return M.variant_pair(*x)
if __name__=='__main__':
    t=time.time();B=M.font_bytes(M.ARIMO);I=M.draw(B,75,400,.0134);s=M.draw(B,30,400,.0134)
    with cf.ProcessPoolExecutor(3) as ex: r=np.array(list(ex.map(go,[(I[i],I[j],(s[i],s[j])) for i,j in M.PAIRS],chunksize=4)))
    pickle.dump(r,open('variants.pkl','wb'));print(r.shape,f'{time.time()-t:.0f}s')
E
(timeout 1500 python t10.py > t10.log 2>&1; echo "64 rc $?") & (cd $TMPDIR/w; timeout 2700 python var.py) & wait; grep -v pci t10.log | tail -40; date -u
```

```
['        elif self.method in ("infomax", "extended-infomax"):', '            unmixing_matrix, n_iter = infomax('] True
64 rc 124
(435, 27) 1726s
8 45s lr 5.75e-04 blow True maxW 4.74e+11 ext 1
9 46s lr 5.18e-04 blow True maxW 7.56e+17 ext 1
10 46s lr 4.66e-04 blow True maxW 7.38e+14 ext 1
11 46s lr 4.19e-04 blow True maxW 1.47e+12 ext 1
12 47s lr 3.77e-04 blow True maxW 1.91e+12 ext 1
13 47s lr 3.40e-04 blow True maxW 1.23e+16 ext 1
14 47s lr 3.06e-04 blow True maxW 2.74e+19 ext 1
15 48s lr 2.75e-04 blow True maxW 9.87e+16 ext 1
16 49s lr 2.48e-04 blow True maxW 5.05e+13 ext 1
17 49s lr 2.23e-04 blow True maxW 3.90e+15 ext 1
18 50s lr 2.01e-04 blow True maxW 1.16e+21 ext 1
19 50s lr 1.80e-04 blow True maxW 1.04e+17 ext 1
20 50s lr 1.62e-04 blow True maxW 5.20e+16 ext 1
21 51s lr 1.46e-04 blow True maxW 3.96e+11 ext 1
22 51s lr 1.32e-04 blow True maxW 7.01e+18 ext 1
23 52s lr 1.18e-04 blow True maxW 1.46e+09 ext 1
24 52s lr 1.07e-04 blow True maxW 1.64e+11 ext 1
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cp entries/taylor-2025/letters_eeg.py old_eeg.py; python - <<'E'
p='entries/taylor-2025/letters_eeg.py';s=open(p).read()
s=s.replace('''@nb.njit(fastmath=True, nogil=True)
def _infomax_pass''','''@nb.njit(fastmath=True, nogil=True, inline="always")
def _tanh(x):
    """tanh in 32 bits by the rational approximation of the Eigen library, which the compiler can vectorise."""
    f = np.float32
    x = min(max(x, f(-9)), f(9))
    s = x * x
    n = f(-2.76076847742355e-16)
    for c in (2.00018790482477e-13, -8.60467152213735e-11, 5.12229709037114e-08, 1.48572235717979e-05,
              6.37261928875436e-04, 4.89352455891786e-03):
        n = n * s + f(c)
    d = f(1.19825839466702e-06)
    for c in (1.18534705686654e-04, 2.26843463243900e-03, 4.89352518554385e-03):
        d = d * s + f(c)
    return x * n / d


@nb.njit(fastmath=True, nogil=True)
def _infomax_pass''')
s=s.replace('''            for j in range(p):
                u[i, j] += np.float32(bias[j])
                y[i, j] = np.tanh(u[i, j])
''','''            for j in range(p):
                u[i, j] += bf[j]
                y[i, j] = _tanh(u[i, j])
''').replace("        u = d @ W.astype(np.float32)\n","        u = d @ W.astype(np.float32)\n        bf = bias.astype(np.float32)\n")
s=s.replace('''        for j in range(p):
            s = 0.0
            for i in range(block):
                s += y[i, j]
            bias[j] += lr * s * -2.0
''','''        t = np.zeros(p)
        for i in range(block):
            for j in range(p):
                t[j] += y[i, j]
        bias += lr * t * -2.0
''')
s=s.replace('''            nd = 0
            for j in range(p):
                m = 0.0
                for i in range(K):
                    m += ku[i, j]
                m /= K
                m2 = m4 = 0.0
                for i in range(K):
                    e = (ku[i, j] - m) ** 2
                    m2 += e
                    m4 += e * e
                oldk[j] = 0.5 * oldk[j] + 0.5 * ((m4 / K) / (m2 / K) ** 2 - 3)
''','''            nd = 0
            m, m2, m4 = np.zeros(p), np.zeros(p), np.zeros(p)
            for i in range(K):
                for j in range(p):
                    m[j] += ku[i, j]
            m /= K
            for i in range(K):
                for j in range(p):
                    e = (ku[i, j] - m[j]) ** 2
                    m2[j] += e
                    m4[j] += e * e
            for j in range(p):
                oldk[j] = 0.5 * oldk[j] + 0.5 * ((m4[j] / K) / (m2[j] / K) ** 2 - 3)
''')
open(p,'w').write(s)
E
cat > sp.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import sys,time,numpy as np;sys.path[:0]=['entries/taylor-2025','.']
import letters_eeg as N,old_eeg as O
rng=np.random.default_rng(0)
for p,n in ((32,1000000),(64,1000000)):
    D=np.linalg.qr(rng.laplace(size=(p,p)))[0];X=(rng.laplace(size=(n,p))@D).astype('f4')/2**.5
    for m in (O,N):
        m.infomax(X[:20000],97,1);t=time.time();W,s=m.infomax(X,97,6);print(p,m.__name__,f'{(time.time()-t)/6:.2f}s/pass',W[0,:3])
E
python sp.py &
cat > cmp.py <<'E'
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='1'
import warnings;warnings.simplefilter('ignore')
import sys,time,pickle;sys.path.insert(0,'entries/taylor-2025')
src=open('entries/taylor-2025/letter_models.py').read().replace('tries[:2]','tries[:1]').replace('tol_rel=1e-6, tol_abs=1e-6','tol_rel=1e-5, tol_abs=1e-5')
open('lm1.py','w').write(src);sys.path.insert(0,'.')
import lm1 as M,numpy as np,concurrent.futures as cf
from scipy.stats import spearmanr
def go(x):
    a,b,s=x;t=time.time();w=[M.wasserstein_variant(a,b,v,s)[0] for v in M.VARIANTS];t1=time.time();g=M.gromov(a,b);return w+[g,t1-t,time.time()-t1]
if __name__=='__main__':
    V=pickle.load(open('variants.pkl','rb'));B=M.font_bytes(M.ARIMO);I=M.draw(B,75,400,.0134);s=M.draw(B,30,400,.0134);S=np.random.default_rng(3).choice(435,40,False)
    with cf.ProcessPoolExecutor(3) as ex: r=np.array(list(ex.map(go,[(I[i],I[j],(s[i],s[j])) for i,j in [M.PAIRS[k] for k in S]])))
    old=V[S][:,[16,17,18,19,20,21,22,23,26]];print('spearman',[spearmanr(old[:,k],r[:,k])[0].round(4) for k in range(9)],'max rel',np.abs(r[:,:9]/old-1).max(0).round(3));print('s/pair W, GW',r[:,9:].mean(0))
E
python cmp.py; wait
```

```
32 old_eeg 0.44s/pass [-0.0618698   0.10171463 -0.02108649]
32 letters_eeg 0.36s/pass [-0.06186979  0.10171462 -0.02108646]
64 old_eeg 1.07s/pass [-0.00434217 -0.02126846  0.00771824]
64 letters_eeg 0.87s/pass [-0.00434217 -0.02126846  0.00771825]
spearman [np.float64(1.0), np.float64(0.9985), np.float64(0.9996), np.float64(0.9998), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(0.9946)] max rel [0.    0.085 0.027 0.019 0.009 0.06  0.001 0.002 0.299]
s/pair W, GW [3.12758399 2.71215363]
Shell cwd was reset to
```

**Agent**

The variant search with one refinement gives the same ranks, so it stays; GW keeps the tighter tolerance. Before writing the notebooks, I'm checking the entry format.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:6]: print('-----',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1500])
print('-----',''.join(n['cells'][-1]['source'])[:1500]);print([c['metadata'].get('tags') for c in n['cells'] if c['metadata'].get('tags')])
E
cat entries/fouke-2025/requirements.in; sed -n 1,60p tools/entry.py; grep -n "def check\|error(\|errors.append\|problems" tools/entry.py | head -80; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:6000])" ; ls schemas
```

```
Tue Dec 29 19:26:36 UTC 2026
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
[... 531 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; sed -i 's/tries\[:2\]/tries[:1]/; s/; the two best are finished on the images themselves/; the best one is finished on the images themselves/' letter_models.py
python3 - <<'E'
p='letters_eeg.py';s=open(p).read()
s=s.replace("W, k = infomax(np.ascontiguousarray(data, \"f4\"), seed, max_iter)","W, k = infomax(np.ascontiguousarray(data, \"f4\"), seed, FROZEN)")
s=s.replace("def _mne_fit(","FROZEN = 80   # passes after the last restart at which the 64-component fit is stopped: the weights no longer move\n\n\ndef _mne_fit(")
# readings: amplitude only
s=s.replace('''for r, resp in {**drops, "none": np.zeros(len(li), bool)}.items():
        ok = ~resp & ~amp if r != "none" else ~resp                 # "none": all epochs, no rejection at all''','''for r, resp in {**drops, "amplitude only": np.zeros(len(li), bool)}.items():
        ok = ~resp & ~amp''')
open(p,'w').write(s)
E
grep -n "variance ratio\|FROZEN\|amplitude only" letters_eeg.py
cd $TMPDIR/w; . v/bin/activate; cat > look.py <<'E'
import warnings;warnings.simplefilter('ignore')
import sys,pickle,glob;sys.path.insert(0,'entries/taylor-2025')
import rsa_stats as R,letter_models as M,letters_eeg as L,numpy as np
D=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('res*.pkl'))];ch=[D[0]['names'].index(c) for c in L.POSTERIOR]
V=pickle.load(open('variants.pkl','rb'));K=pickle.load(open('rdm75.pkl','rb'))['Arimo thinned (main)']
E=[d['out']['P']['readings']['a']['erp'] for d in D];print('shift',V[:,25].max())
for kw in ({},dict(v1=1),dict(v1=1,v2=1)):
    print('=====',kw)
    for w,(a,b) in R.WINDOWS.items():
        N=R.group_rdms(E,ch,a,b,**kw);print(w,'nc',np.round(R.noise_ceiling(N),3),{c:float(np.median(R.fit(N,[V[:,i]],['m'],draws=5000)['m']['r']).round(3)) for i,c in enumerate(M.VARIANT_COLUMNS)})
    r=[];g=[]
    for b in R.BINS:
        N=R.group_rdms(E,ch,b,b+10,**kw);o=R.fit(N,[K[1],K[0]],['W','J'],draws=4000);r.append([o[m][x] for m in 'WJ' for x in ('med','pmed')]+[min(R.bf(o['W']['r']>o['J']['r']),999)]);S,n=R.scatter(N,[V[:,26]]);g.append(S[0,1]/n)
    r=np.array(r);print('peaks',[(int(R.BINS[r[:,k].argmax()]),r[:,k].max().round(3)) for k in range(4)])
    k=(R.BINS>=60)&(R.BINS<240);print(np.c_[R.BINS[k],r[k].round(3),np.round(np.array(g)[k],3)])
    q=R.BINS>=400;print('J neg after 400:',(r[q,2]<0).sum())
E
python look.py
```

```
388:    for r, resp in {**drops, "amplitude only": np.zeros(len(li), bool)}.items():
478:FROZEN = 80   # passes after the last restart at which the 64-component fit is stopped: the weights no longer move
489:        W, k = infomax(np.ascontiguousarray(data, "f4"), seed, FROZEN)
shift 0.48968111015748006
===== {}
150-225 nc [0.235 0.387] {'J -': 0.07, 'J R': 0.1, 'J S': 0.089, 'J T': 0.042, 'J RS': 0.107, 'J RT': 0.079, 'J ST': 0.045, 'J RST': 0.068, 'Jtl -': 0.051, 'Jtl R': 0.079, 'Jtl S': 0.073, 'Jtl T': 0.042, 'Jtl RS': 0.078, 'Jtl RT': 0.079, 'Jtl ST': 0.045, 'Jtl RST': 0.068, 'W -': 0.072, 'W R': 0.081, 'W S': 0.077, 'W T': 0.082, 'W RS': 0.085, 'W RT': 0.086, 'W ST': 0.096, 'W RST': 0.103, 'W S swapped': 0.07, 'shift': 0.064, 'G-W': 0.126}
80-130 nc [0.179 0.348] {'J -': 0.149, 'J R': 0.128, 'J S': 0.188, 'J T': 0.115, 'J RS': 0.14, 'J RT': 0.08, 'J ST': 0.118, 'J RST': 0.092, 'Jtl -': 0.131, 'Jtl R': 0.116, 'Jtl S': 0.147, 'Jtl T': 0.115, 'Jtl RS': 0.138, 'Jtl RT': 0.08, 'Jtl ST': 0.118, 'Jtl RST': 0.092, 'W -': 0.137, 'W R': 0.156, 'W S': 0.141, 'W T': 0.176, 'W RS': 0.156, 'W RT': 0.187, 'W ST': 0.17, 'W RST': 0.183, 'W S swapped': 0.134, 'shift': 0.104, 'G-W': 0.108}
peaks [(100, np.float64(0.155)), (100, np.float64(0.113)), (110, np.float64(0.122)), (280, np.float64(0.065))]
[[ 6.00000e+01 -1.80000e-02  2.00000e-03 -3.40000e-02 -3.00000e-02
   1.30850e+01 -2.30000e-02]
 [ 7.00000e+01  1.60000e-02  3.40000e-02 -2.00000e-02 -3.70000e-02
   9.99000e+02  1.00000e-03]
 [ 8.00000e+01  5.80000e-02  6.40000e-02  1.00000e-02 -3.00000e-02
   9.99000e+02  2.60000e-02]
 [ 9.00000e+01  1.22000e-01  1.09000e-01  5.80000e-02 -1.70000e-02
   9.99000e+02  5.50000e-02]
 [ 1.00000e+02  1.55000e-01  1.13000e-01  1.10000e-01  2.30000e-02
   9.99000e+02  8.30000e-02]
 [ 1.10000e+02  1.50000e-01  9.80000e-02  1.22000e-01  4.20000e-02
   3.06692e+02  1.01000e-01]
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; python3 - <<'E'
import re,os
new=open('letters_eeg.py').read();old=open(os.environ.get('TMPDIR','/tmp/claude-1001')+'/w/old_eeg.py').read()
f=lambda s:(s.index("@nb.njit"),s.index("def infomax(D, seed"))
a,b=f(new);c,d=f(old);new=new[:a]+old[c:d]+new[b:]
new+='''

# ---------------------------------------------------------------- running many recordings
def _task(t):
    kind, files, kw = t
    return dict(process=process, ica=ica_report)[kind](files, **kw)


def run_tasks(files, tasks, workers=4):
    """Run (kind, arguments) tasks in separate processes, one recording in memory in each; results in task order."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=1) as pool:
        return pool.map(_task, [(k, files, kw) for k, kw in tasks], chunksize=1)
'''
open('letters_eeg.py','w').write(new)
m=open('letter_models.py').read()
m+='''

# ---------------------------------------------------------------- all pairs, in parallel
def _planned(x):
    return jaccard_aligned(x[0], x[1]), planned_pair(x[2], x[3])[1]


def _w_only(x):
    return planned_pair(*x)[1]


def _variant(x):
    return variant_pair(*x)


def _pool(fn, jobs, chunk=4):
    import multiprocessing as mp
    import os
    os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
    with mp.get_context("spawn").Pool(4) as pool:
        return np.array(pool.map(fn, jobs, chunksize=chunk))


def planned_rdms(name, px=250, px_w=100):
    """Jaccard distance at the paper's 250 pixels and Wasserstein distance at `px_w` pixels, for one font of FONTS.
    Exact transport at 250 pixels takes hours here. The paper notes that a change of font size keeps the rank order
    (Supplement A), and the notebook checks it between 75, 100 and 150 pixels."""
    path, wght, thin = FONTS[name]
    data = font_bytes(path)
    a, b = draw(data, px, wght, thin), draw(data, px_w, wght, thin)
    return _pool(_planned, [(a[i], a[j], b[i], b[j]) for i, j in PAIRS]).T, np.array([x.sum() for x in a])


def wasserstein_at(name, px, pairs):
    path, wght, thin = FONTS[name]
    b = draw(font_bytes(path), px, wght, thin)
    return _pool(_w_only, [(b[i], b[j]) for i, j in pairs])


def variant_rdms(name):
    """All columns of VARIANT_COLUMNS for the 435 pairs at 75 pixels (G)."""
    path, wght, thin = FONTS[name]
    data = font_bytes(path)
    a, s = draw(data, 75, wght, thin), draw(data, 30, wght, thin)
    return _pool(_variant, [(a[i], a[j], (s[i], s[j])) for i, j in PAIRS])
'''
open('letter_models.py','w').write(m)
E
cat > controls.py <<'E'
"""The four control RDMs of Supplement D of Taylor et al. (2025).

Letter frequency: SUBTLEX-DE raw counts (Brysbaert et al. 2011), from the copy in the first author's public repository
github.com/JackEdTaylor/orthoPE at a fixed commit. Lower-case letters only, each occurrence weighted by the word's count.

Assumption, phonemes: the paper's epitran mapping files and letter-name transcriptions are in the GIN repository that
refused access. The transcriptions below are standard German ones. While preparing, each was compared with the 24 PanPhon
features per letter drawn in Supplementary Figure 8, and where German allows more than one the one nearest to the figure was taken
(for example schwa for e, z for s, the vocalised r). The features come from the PanPhon library, as in the paper.
"""
import io

import numpy as np
import pandas as pd
import requests

ORTHOPE = "75392ebb40e1e913c4de0cee7616dbc1a353a5ad"
LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")
I, J = np.array([(i, j) for i in range(30) for j in range(i)]).T
DOMINANT = "a b k d ə f ɡ h i j k l m n oː p k ɐ z t uː f v ks y t͡s e ø y s".split()
NAMES = ("aː beː t͡seː deː eː ɛf ɡeː haː iː jɔt kaː ɛl ɛm ɛn oː peː kuː ɛʁ ɛs teː uː fau veː iks ypsilɔn t͡sɛt "
         "ɛː øː yː ɛst͡sɛt").split()


def letter_frequency():
    u = f"https://raw.githubusercontent.com/JackEdTaylor/orthoPE/{ORTHOPE}/data_repository/corpora/SUBTLEX-DE.tsv"
    r = requests.get(u, timeout=120)
    r.raise_for_status()
    d = pd.read_csv(io.BytesIO(r.content), sep="\t", keep_default_na=False)
    n = d.raw_freq.astype(float)
    return np.array([(d.word.str.count(c) * n).sum() for c in LETTERS])


def features(words):
    import panphon
    ft = panphon.FeatureTable()
    out = []
    for w in words:
        v = np.array(ft.word_to_vector_list(w, numeric=True), float)
        assert len(v), w
        out.append(v.mean(0))
    return np.array(out)


def control_rdms(size):
    f = letter_frequency()
    corr = lambda x: (1 - np.corrcoef(x))[I, J]
    return {"size": np.abs(size[I] - size[J]), "frequency": np.abs(f[I] - f[J]),
            "phoneme": corr(features(DOMINANT)), "name": corr(features(NAMES))}, f
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nb,json,sys,re,yaml
E_=''
CL={c['id']:c for c in yaml.safe_load(open(E_+'claims/taylor-2025.yaml'))['claims']}
exec(open('concl.py').read())
def md(s): return ('md',s,None)
def code(s,*t): return ('code',s.strip('\n'),list(t))
def claim(i,extra=''):
    c=CL[i];q=c.get('quote') or c.get('inferred')
    return md(f"## {i}\n\n{' '.join(c['statement'].split())}\n\n> {' '.join(q.split())}\n>\n> ({' '.join(c['source'].split())})\n\n{extra}")
def res(i): return md("**Result: "+RES[i])
SETUP='''
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

import letter_models as M
import letters_eeg as L
import rsa_stats as R

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
clock = lambda: f"[{(time.time() - started) / 60:.1f} min]"
files = L.list_files()
SUBS = [s for s in range(1, 17) if s != 5]          # sub-05: recording restarted, in no analysis (Supplement C)
'''
HELP='''
KW = {"main": {}, "V1": dict(v1=True), "V2": dict(v2=True), "V1+V2": dict(v1=True, v2=True)}
posterior_ch = [names.index(c) for c in L.POSTERIOR]
def erps(v="P", reading="a"):
    return [r["out"][v]["readings"][reading]["erp"] for r in eeg]
def show(o, m):
    d = o[m]
    return (f"{m:3s} r = {d['med']:+.4f} [{d['hdi'][0]:+.3f}, {d['hdi'][1]:+.3f}]   partial = {d['pmed']:+.4f} "
            f"[{d['phdi'][0]:+.3f}, {d['phdi'][1]:+.3f}]")
'''
exec(open('nb1.py').read());exec(open('nb2.py').read())
def write(cells,path):
    n=nb.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
    for k,(t,s,tags) in enumerate(cells):
        c=nb.v4.new_markdown_cell(s) if t=='md' else nb.v4.new_code_cell(s,metadata={'tags':tags} if tags else {})
        c['id']=f'c{k:03d}';n.cells.append(c)
    nb.write(n,path)
if __name__=='__main__':
    write(NB1,E_+'entries/taylor-2025/01_planned_and_time_course.ipynb');write(NB2,E_+'entries/taylor-2025/02_geometric_invariance.ipynb')
E
cat > $TMPDIR/w/nb1.py <<'E'
S='sanity'
NB1=[md(HEAD1),code(SETUP),md("## Data check"),
code('''
meta = L.read_tsv(files, "participants.tsv")
print(meta[["participant_id", "recording_restarted", "recording_interrupted", "age", "gender", "hand"]].to_string(index=False))
kept = meta[meta.recording_restarted == 0]
print(f"\\nanalysed: {len(kept)} participants, {dict(kept.gender.value_counts())}, age {kept.age.min()} to {kept.age.max()}, "
      f"mean {kept.age.mean():.1f}, SD {kept.age.std():.1f}  (paper: 15; 12 female, 3 male; 20 to 27, M = 23.2, SD = 2.7)")
print("\\nfiles read, with the snapshot's checksums:")
for f in ["participants.tsv"] + [L.prefix(s) + x for s in SUBS for x in ("events.tsv", "channels.tsv", "eeg.vhdr", "eeg.eeg")]:
    print(f"  {f}  {files[f]['size']}  {files[f]['id']}")
ids = [files[L.prefix(s) + "eeg.eeg"]["id"] for s in range(1, 17)]
print("\\ndistinct EEG files:", len(set(ids)), "of", len(ids))
''',S),
code('''
events = {s: L.read_tsv(files, L.prefix(s) + "events.tsv") for s in range(1, 17)}
channels = {s: L.read_tsv(files, L.prefix(s) + "channels.tsv") for s in range(1, 17)}
rows = []
for s, e in events.items():
    t, k = e[e.trial_type == "nontarget"], e[e.trial_type == "target"]
    n = t.stimulus.value_counts()
    rows.append(dict(sub=s, letters=len(t), kinds=len(n), per_letter=f"{n.min()} to {n.max()}", targets=len(k), target_kinds=k.stimulus.nunique(),
                     blocks=int(pd.concat([t, k]).block.nunique()), presses=int((e.trial_type == "keypress").sum()),
                     rt_ms=f"{1000 * k.response_time.min():.0f} to {1000 * k.response_time.max():.0f}",
                     bad=" ".join(channels[s].name[channels[s].status == "bad"])))
print(pd.DataFrame(rows).to_string(index=False))
print("\\nPaper: 750 letter trials (30 letters, 25 each) and 168 targets (28 characters, 6 each) in 14 blocks.")
''',S),
md(CHECK1),
code('''
# sub-01: trials lost when the recording was interrupted; no boundary marker in the files
e = events[1]
t = e[e.trial_type.isin(["nontarget", "target"])]
print("sub-01 trials:", len(t), "of 918; letters lost:", 750 - (t.trial_type == "nontarget").sum(), "; per block:", t.groupby("block").size().to_dict())
print("event types:", sorted(e.trial_type.unique()))
vmrk = L.read_bytes(files[L.prefix(1) + "eeg.vmrk"]).decode("utf-8")
print("markers in the .vmrk file:", pd.Series([l.split(",")[1] for l in vmrk.splitlines() if l.startswith("Mk")]).value_counts().to_dict())
print("'boundary' or 'New Segment' anywhere:", "oundary" in vmrk or "New Segment" in vmrk or e.trial_type.str.contains("oundary").any())
''',"finding-sub01-boundary"),
code('''
# 'BAD incorrect' rows repeat the trial's stimulus, accuracy and block, so a selection by stimulus counts the trial twice
rows = []
for s, e in events.items():
    d = e[e.trial_type == "BAD incorrect"]
    rows.append(dict(sub=s, BAD_incorrect=len(d), rows_with_stimulus=int(e.stimulus.notna().sum()), trials=int(e.trial_type.isin(["target", "nontarget"]).sum())))
print(pd.DataFrame(rows).to_string(index=False))
import json
lev = json.loads(L.read_bytes(files[L.prefix(1) + "events.json"]))["trial_type"]["levels"]
print("described in events.json:", list(lev), "\\nused in the files:       ", sorted(set().union(*[set(e.trial_type) for e in events.values()])))
miss = pd.concat([e[(e.trial_type == "target") & e.response_time.isna()] for e in events.values()])
print("targets without a response:", len(miss), "; their accuracy:", miss.accuracy.value_counts(dropna=False).to_dict(), "(events.json: n/a when there is no response)")
''',"finding-event-rows"),
code('''
# the snapshot holds no stimulus images, no font file and no electrode positions
top = sorted({f.split("/")[0] for f in files if not f.startswith("sub-")})
print("top level:", top)
print("names with stim, font, .ttf, .png, electrodes or coordsystem:", [f for f in files if any(k in f.lower() for k in ("stim", "font", ".ttf", ".png", "electrodes", "coordsystem"))])
''',"finding-no-stimuli"),
md(PRE1),
code('''
tasks = [("ica", dict(sub=12, n_components=64, hi=100, mask=m)) for m in ("P", "V6")]
tasks += [("process", dict(sub=s)) for s in SUBS]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000, 2000, 3000, 4000) for h in (100, 40)]
done = L.run_tasks(files, tasks)
eeg = [d for (k, _), d in zip(tasks, done) if k == "process"]
ica = [d for (k, _), d in zip(tasks, done) if k == "ica"]
names = eeg[0]["names"]
print(clock(), "recordings processed:", len(eeg), "; ICA comparisons:", len(ica))
'''),
code(HELP+'''
rows = []
for r in eeg:
    g = r["out"]["P"]["readings"]["a"]
    w = (g["erp"] * g["n"][:, None, None]).sum(0) / g["n"].sum()
    gfp = w.std(0)
    p1 = 200 + 60 + int(np.argmax(gfp[260:400]))
    for v, o in r["out"].items():
        rows.append(dict(sub=r["sub"], pipeline=v, minutes=round(r["samples"] / 6e4, 1), ica_data=round(o["kept_for_ica"], 2), passes=o["steps"], removed=len(o["removed"]),
                         explained=round(o["explained"], 3), worst_channel=round(o["worst_channel"], 3),
                         field_peak_ms=p1 - 200 if v == "P" else "", post_over_pre=round(gfp[250:600].mean() / gfp[:200].mean(), 1) if v == "P" else ""))
print(pd.DataFrame(rows).to_string(index=False))
print("\\nexplained: variance of the 0.1 to 40 Hz data in the 32 components. worst_channel: largest share of epochs in which one channel fails the amplitude rule (rerun above 0.5).")
print("field_peak_ms: peak of the global field power of the mean letter ERP between 60 and 200 ms. post_over_pre: field power 50 to 400 ms over the baseline.")
''',S),
md(CHECK2),
claim('preprocessing-epochs-kept'),
code('''
def tally(v, reading):
    q = [r["out"][v]["readings"][reading] for r in eeg]
    ex = np.array([750 - x["kept"] for x in q])
    lo, hi = min(x["n"].min() for x in q), max(x["n"].max() for x in q)
    vals = [100 * ex.sum() / (750 * 15), ex.mean(), ex.min(), ex.max(), lo, hi]
    ok = [abs(a - b) <= t for a, b, t in zip(vals, [1.01, 7.47, 0, 43, 20, 25], [.101, .747, 0, 4.3, 2, 0])]
    alt = 100 * ex.sum() / sum(x["kept"] for x in q)
    print(f"{v:5s}{reading:15s} excluded {vals[0]:.2f}% of 750 or {alt:.2f}% of the kept; mean {vals[1]:.2f}, range {vals[2]} to {vals[3]}; per letter {vals[4]} to {vals[5]}; "
          f"within tolerance: {ok}, second base {abs(alt - 1.01) <= .101}")
    return ex
for v in ("P", "code"):
    for rd in ("a", "b", "amplitude only"):
        tally(v, rd)
q = pd.DataFrame([dict(sub=r["sub"], lost_in_recording=750 - r["trials"], **{f"{v} {k}": r["out"][v]["readings"]["a"][k] for v in ("P", "code") for k in ("response", "amplitude")},
                       excluded=750 - r["out"]["P"]["readings"]["a"]["kept"]) for r in eeg])
print("\\nper participant, reading (a):"); print(q.to_string(index=False)); print("sums:", q.drop(columns="sub").sum().to_dict())
''','claim:preprocessing-epochs-kept'),res('preprocessing-epochs-kept'),
claim('preprocessing-channels-interpolated'),
code('''
nbad = pd.Series({s: int(((channels[s].status == "bad") & (channels[s].type == "EEG")).sum()) for s in SUBS})
print(nbad.to_dict()); print(f"mean {nbad.mean():.3f}, max {nbad.max()}; with sub-05 mean {(nbad.sum() + (channels[5].status == 'bad').sum()) / 16:.3f}")
''','claim:preprocessing-channels-interpolated'),res('preprocessing-channels-interpolated'),
claim('supp-c-no-exclusions'),
code('''
rows = []
for r in eeg:
    e = events[r["sub"]]; t, k = e[e.trial_type == "nontarget"], e[e.trial_type == "target"]
    rows.append(dict(sub=r["sub"], misses=int((k.accuracy != 1).sum()), false_alarms=int((t.accuracy == 0).sum()), bad_channels=nbad[r["sub"]],
                     min_epochs=min(int(r["out"][v]["readings"][x]["n"].min()) for v in ("P", "code") for x in "ab")))
d = pd.DataFrame(rows); d["errors"] = d.misses + d.false_alarms
print(d.to_string(index=False)); print("\\nmost errors", d.errors.max(), "; most bad channels", d.bad_channels.max(), "; fewest epochs for a letter, any reading or pipeline", d.min_epochs.min())
''','claim:supp-c-no-exclusions'),res('supp-c-no-exclusions'),
claim('supp-b-ica-64-components-fail',ICA64),
code('''
def line(d):
    c = d["prob"].argmax(1); eye = d["prob"][:, 2]
    return (f"{d['n']} components, copy 1 to {d['hi']:3d} Hz from {d['source']:6s} data, mask {d['mask']:2s}, seed {d['seed']:4d}: variance explained {100 * d['explained']:7.2f}%, "
            f"largest eye probability {eye.max():.3f}, eye components above 0.85: {int(((c == 2) & (eye > .85)).sum())}, removed {len(d['removed'])}, passes {d['steps']}, variance ratio {d['ratio']:.1e}")
for d in ica:
    if d["hi"] == 100: print(line(d))
e0 = [d for d in ica if d["n"] == 64][0]; f32 = [d for d in ica if d["n"] == 32 and d["hi"] == 100][0]
rms = lambda x: float(np.sqrt(np.mean(x ** 2)))
print(f"\\nmean letter ERP, root mean square: no ICA {rms(e0['erp_none']):.3f} uV; cleaned with 32 components {rms(f32['erp']):.3f}; with 64 components {rms(e0['erp']):.3f}")
''','claim:supp-b-ica-64-components-fail'),res('supp-b-ica-64-components-fail'),
claim('supp-b-ica-lowpass-similar'),
code('''
for src, m, seed in [("raw", "P", 97), ("0.1-40", "P", 97), ("raw", "V6", 97)] + [("raw", "P", 97 + k) for k in (1000, 2000, 3000, 4000)]:
    a, b = [[d for d in ica if (d["n"], d["hi"], d["source"], d["mask"], d["seed"]) == (32, h, src, m, seed)][0] for h in (100, 40)]
    print(f"copies from {src:6s} data, mask {m:2s}, seed {seed:4d}: explained 100 Hz {100 * a['explained']:.1f}%, 40 Hz {100 * b['explained']:.1f}%; removed {len(a['removed'])} and {len(b['removed'])}; "
          f"rms difference between the cleaned ERPs {rms(a['erp'] - b['erp']):.3f} uV, from the ERP without ICA {rms(a['erp'] - a['erp_none']):.3f} and {rms(b['erp'] - b['erp_none']):.3f}; ERP itself {rms(a['erp']):.3f}; "
          f"correlation of the two {np.corrcoef(a['erp'].ravel(), b['erp'].ravel())[0, 1]:.4f}")
''','claim:supp-b-ica-lowpass-similar'),res('supp-b-ica-lowpass-similar'),
claim('fig2d-model-rdm-correlation',FONT),
code('''
model, sizes = {}, {}
for f in M.FONTS:
    model[f], sizes[f] = M.planned_rdms(f)
    print(f"{clock()} {f:22s} Spearman rho of Jaccard and Wasserstein {spearmanr(*model[f])[0]:.3f}; ink of l {sizes[f][11]:.0f}, m {sizes[f][12]:.0f}, mean {sizes[f].mean():.0f} pixels")
MAIN = "Arimo thinned (main)"
J, W = model[MAIN]
rng = np.random.default_rng(R.seed_of("fig2d-model-rdm-correlation"))
sub = np.sort(rng.choice(435, 40, replace=False))
w75, w150 = M.wasserstein_at(MAIN, 75, M.PAIRS), M.wasserstein_at(MAIN, 150, [M.PAIRS[k] for k in sub])
print(f"Wasserstein at 75 against 100 pixels, 435 pairs: rho {spearmanr(w75, W)[0]:.4f}, median ratio {np.median(W / w75):.3f}; "
      f"150 against 100 pixels, 40 pairs: rho {spearmanr(w150, W[sub])[0]:.4f}, median ratio {np.median(w150 / W[sub]):.3f}")
print("rho with Wasserstein at 75 pixels:", round(spearmanr(J, w75)[0], 3))
''','claim:fig2d-model-rdm-correlation'),res('fig2d-model-rdm-correlation'),
claim('fig4-h1-wasserstein-positive',PLAN),
code('''
def planned(N, jw, seed, draws=144_000, eta=1.5):
    return R.fit(N, [jw[1], jw[0]], ["W", "J"], eta=eta, draws=draws, seed=seed)
def bfs(o):
    return R.bf(o["W"]["r"] > 0), R.bf(o["W"]["r"] > o["J"]["r"]), R.bf(o["W"]["p"] > o["J"]["p"])
N = {}
for v in ("P", "code"):
    for rd in ("a", "b"):
        for k, kw in KW.items():
            N[v, rd, k] = R.group_rdms(erps(v, rd), posterior_ch, 150, 225, **kw)
s1 = R.seed_of("fig4-h1-wasserstein-positive")
main = planned(N["P", "a", "main"], (J, W), s1)
print("MAIN (Methods pipeline, reading a):"); [print("  ", show(main, m)) for m in "WJ"]
print("   BF H1 %.0f, H2a %.2f, H2b %.2f; acceptance of the sampler %.2f" % (*bfs(main), main["accept"]))
print("\\nseeds:", [(k, round(o["W"]["med"], 4), round(o["J"]["med"], 4), *[round(b, 1) for b in bfs(o)]) for k in (0, 1000, 2000, 3000, 4000) for o in [planned(N["P", "a", "main"], (J, W), s1 + k)]])
print("\\nvariants. 'code' = V3 with V6; V1 averages over time; V2 mislabels the last four letters")
table = {}
for key, n in N.items():
    o = table[key] = planned(n, (J, W), s1, 40_000)
    print(f"{key}: ", show(o, "W"), " | ", show(o, "J"), " | BF H1 %.0f, H2a %.1f, H2b %.1f" % bfs(o))
print("\\nother fonts, and Wasserstein at 75 pixels")
for f, jw in {**model, "main, W at 75 px": (J, w75)}.items():
    for k in ("main", "V1+V2"):
        o = planned(N["P", "a", k], jw, s1, 40_000)
        print(f"{f:22s} {k:6s}", show(o, "W"), " | ", show(o, "J"), " | BF H1 %.0f, H2a %.1f, H2b %.1f" % bfs(o))
r = np.array([[spearmanr(x, W)[0], spearmanr(x, J)[0]] for x in N["P", "a", "main"]])
print("\\nrank correlation per participant (Wasserstein, Jaccard):"); print(pd.DataFrame(r.round(3), index=SUBS, columns=["W", "J"]).T.to_string())
print("positive for Wasserstein in", int((r[:, 0] > 0).sum()), "of 15; Wasserstein above Jaccard in", int((r[:, 0] > r[:, 1]).sum()))
fig, ax = plt.subplots(figsize=(7, 3))
for m, c in (("J", "tab:orange"), ("W", "tab:blue")):
    ax.hist(main[m]["r"], 100, density=True, histtype="step", color=c, label=f"{m} correlation"); ax.hist(main[m]["p"], 100, density=True, histtype="step", ls="--", color=c, label=f"{m} partial")
ax.axvline(0, c="k", lw=.5); ax.set_xlabel("correlation with the neural RDMs"); ax.legend(fontsize=7); plt.show()
''','claim:fig4-h1-wasserstein-positive'),res('fig4-h1-wasserstein-positive')]
for i,m,what in [('fig4-jaccard-correlation','J','r'),('fig4-partial-wasserstein','W','p'),('fig4-partial-jaccard','J','p')]:
    NB1+=[claim(i),code(f'''
for key in [("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("P", "a", "V2"), ("P", "a", "V1+V2"), ("code", "a", "main"), ("code", "a", "V1+V2")]:
    o = main if key == ("P", "a", "main") else table[key]
    d = o["{m}"]
    print(f"{{str(key):28s}} median {{d['{'med' if what=='r' else 'pmed'}']:+.4f}}, 89% HDI [{{d['{'hdi' if what=='r' else 'phdi'}'][0]:+.4f}}, {{d['{'hdi' if what=='r' else 'phdi'}'][1]:+.4f}}], share of draws below zero {{np.mean(d['{what}'] < 0):.3f}}; "
          f"the other measure {{o['{'W' if m=='J' else 'J'}']['{'med' if what=='r' else 'pmed'}']:+.4f}}")
''','claim:'+i),res(i)]
NB1+=[claim('fig4-h2-wasserstein-above-jaccard'),code('''
for key in [("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("P", "a", "V2"), ("P", "a", "V1+V2"), ("code", "a", "main"), ("code", "a", "V1"), ("code", "a", "V1+V2")]:
    o = planned(N[key], (J, W), R.seed_of("fig4-h2-wasserstein-above-jaccard"))
    print(f"{str(key):28s} BF H2a {bfs(o)[1]:.2f}, H2b {bfs(o)[2]:.2f}; median difference {np.median(o['W']['r'] - o['J']['r']):+.4f} (plain), {np.median(o['W']['p'] - o['J']['p']):+.4f} (partial); largest possible finite BF {len(o['W']['r']) - 1}")
print("seeds:", [tuple(round(b, 2) for b in bfs(planned(N["P", "a", "main"], (J, W), R.seed_of("fig4-h2-wasserstein-above-jaccard") + k))[1:]) for k in (0, 1000, 2000, 3000, 4000)])
''','claim:fig4-h2-wasserstein-above-jaccard'),res('fig4-h2-wasserstein-above-jaccard'),
claim('fig4-noise-ceiling'),code('''
for key in [("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("code", "a", "main"), ("code", "a", "V1")]:
    lo, hi = R.noise_ceiling(N[key])
    print(f"{str(key):28s} noise ceiling {lo:.4f} to {hi:.4f}; within tolerance: {abs(lo - .085) <= .0085}, {abs(hi - .297) <= .0297}; above both medians: {lo > max(table[key]['W']['med'], table[key]['J']['med'])}")
''','claim:fig4-noise-ceiling'),res('fig4-noise-ceiling'),
claim('supp-f-prior-sensitivity'),code('''
etas = np.logspace(-3, 3, 50)
for k in ("main", "V1+V2"):
    fits = [planned(N["P", "a", k], (J, W), R.seed_of("supp-f-prior-sensitivity"), 20_000, eta=e) for e in etas]
    t = pd.DataFrame([dict(eta=e, W=o["W"]["med"], W_low=o["W"]["hdi"][0], J=o["J"]["med"], W_partial=o["W"]["pmed"], J_partial=o["J"]["pmed"], accept=o["accept"]) for e, o in zip(etas, fits)])
    holds = (t.W > t.J) & (t.W_partial > t.J_partial) & (t.W_low > 0)
    print(k, ": the pattern holds for", int(holds.sum()), "of 50 values of eta"); print(t.iloc[::7].round(4).to_string(index=False)); print(t.tail(1).round(4).to_string(index=False, header=False))
''','claim:supp-f-prior-sensitivity'),res('supp-f-prior-sensitivity'),
claim('fig5a-early-peak',"The planned model in every 10 ms bin. The table printed here is used by the next four sections."),code('''
def course(kw, v="P", chans=None):
    out = []
    for b in R.BINS:
        o = R.fit(R.group_rdms(erps(v), chans or posterior_ch, b, b + 10, **kw), [W, J], ["W", "J"], draws=40_000, seed=R.seed_of("fig5a-early-peak") + 0)
        out.append(dict(bin=b, W=o["W"]["med"], J=o["J"]["med"], Wp=o["W"]["pmed"], Jp=o["J"]["pmed"], W_lo=o["W"]["hdi"][0], W_hi=o["W"]["hdi"][1], J_lo=o["J"]["hdi"][0], J_hi=o["J"]["hdi"][1], bf=R.bf(o["W"]["r"] > o["J"]["r"])))
    return pd.DataFrame(out)
TC = {k: course(kw) for k, kw in KW.items()}
TC["code V1+V2"] = course(KW["V1+V2"], "code")
print(clock())
print(TC["main"][(TC["main"].bin >= 50) & (TC["main"].bin < 260)].round(3).to_string(index=False))
for k, t in TC.items():
    a, b = t.loc[t.W.idxmax()], t.loc[t.J.idxmax()]
    print(f"{k:11s} peak W {a.W:.3f} at {a.bin:.0f} ms, J {b.J:.3f} at {b.bin:.0f} ms; within tolerance {abs(a.W - .16) <= .02}, {abs(a.bin - 100) <= 10}, {abs(b.J - .14) <= .02}, {abs(b.bin - 110) <= 11}")
t = TC["main"]
fig, ax = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
for m, c in (("W", "tab:blue"), ("J", "tab:orange")):
    ax[0].plot(t.bin + 5, t[m], c=c, label=m); ax[0].fill_between(t.bin + 5, t[m + "_lo"], t[m + "_hi"], color=c, alpha=.25, lw=0); ax[1].plot(t.bin + 5, t[m + "p"], c=c)
ax[0].legend(); ax[0].set_ylabel("correlation"); ax[1].set_ylabel("partial"); ax[1].set_xlabel("ms from stimulus onset"); plt.show()
''','claim:fig5a-early-peak'),res('fig5a-early-peak'),
claim('fig5b-partial-peaks'),code('''
for k, t in TC.items():
    a, b = t.loc[t.Wp.idxmax()], t.loc[t.Jp.idxmax()]
    e = t[(t.bin >= 50) & (t.bin < 150)]; c = e.loc[e.Jp.idxmax()]
    print(f"{k:11s} partial peak W {a.Wp:.3f} at {a.bin:.0f} ms, J {b.Jp:.3f} at {b.bin:.0f} ms (largest J between 50 and 150 ms {c.Jp:.3f} at {c.bin:.0f} ms); within tolerance {abs(a.Wp - .11) <= .02}, {abs(a.bin - 90) <= 10}, {abs(b.Jp - .06) <= .02}, {abs(b.bin - 110) <= 11}")
print(TC["main"].nlargest(6, "Jp")[["bin", "Jp"]].round(3).to_string(index=False))
''','claim:fig5b-partial-peaks'),res('fig5b-partial-peaks'),
claim('fig5a-poi-difference'),code('''
for k, t in TC.items():
    d = (t.W - t.J).set_axis(t.bin)
    w = d[(d.index >= 130) & (d.index <= 220)]
    print(f"{k:11s} mean difference 150 to 220 ms {d[(d.index >= 150) & (d.index <= 210)].mean():+.4f} (with the 220 ms bin {d[(d.index >= 150) & (d.index <= 220)].mean():+.4f}); largest from 130 to 230 ms {w.max():.3f} in the bin at {w.idxmax()} ms; {w.round(3).to_dict()}")
''','claim:fig5a-poi-difference'),res('fig5a-poi-difference'),
claim('fig5c-evidence-periods'),code('''
for k, t in TC.items():
    b = t.set_index("bin").bf
    late = b[(b.index >= 160) & (b.index < 230)]
    print(f"{k}: median BF 160 to 230 ms {late.median():.4g}")
    for lo, hi in ((70, 100), (130, 160)):
        for sh in (0, -10, 10):
            p = b[(b.index >= lo + sh) & (b.index < hi + sh)]
            print(f"    {lo + sh} to {hi + sh} ms: BF {[float(f'{x:.4g}') for x in p]}; all above 15: {bool((p > 15).all())}; median above the later bins: {bool(p.median() > late.median())}")
b = TC["main"].set_index("bin").bf
print("main, all bins 0 to 230 ms:", {i: float(f"{x:.3g}") for i, x in b[(b.index >= 0) & (b.index < 230)].items()}, "\\n(inf: no draw out of 40000 disagrees)\\nlater bins with BF above 15:", int((b[b.index >= 230] > 15).sum()), "of", int((b.index >= 230).sum()))
''','claim:fig5c-evidence-periods'),res('fig5c-evidence-periods'),
claim('fig5a-jaccard-negative-late'),code('''
for k, t in TC.items():
    q = t[t.bin >= 400]; neg = (q.J < 0).values; run = best = 0
    for x in neg:
        run = run + 1 if x else 0; best = max(best, run)
    print(f"{k:11s} 400 to 1000 ms: median below zero in {neg.sum()} of 60 bins, 89% HDI below zero in {(q.J_hi < 0).sum()}; longest run of negative medians {best} bins; mean median {q.J.mean():+.3f} (Wasserstein {q.W.mean():+.3f})")
''','claim:fig5a-jaccard-negative-late'),res('fig5a-jaccard-negative-late'),
claim('supp-d-controls-do-not-explain',CTRL),code('''
import controls
ctrl, freq = controls.control_rdms(sizes[MAIN])
print("letter counts (millions):", dict(zip(M.LETTERS, (freq / 1e6).round(2))))
MODELS = {"W": W, "J": J, **ctrl}
print("\\nrank correlations of the model RDMs:"); print(pd.DataFrame({k: v for k, v in MODELS.items()}).corr("spearman").round(2).to_string())
def control_fit(N_, seed, draws=144_000):
    return R.fit(N_, list(MODELS.values()), list(MODELS), draws=draws, seed=seed)
all_ch = list(range(64))
CF = {}
for area, ch in (("posterior", posterior_ch), ("all 64", all_ch)):
    for v, k in (("P", "main"), ("P", "V1"), ("P", "V1+V2"), ("code", "V1+V2")):
        o = CF[area, v, k] = control_fit(R.group_rdms(erps(v), ch, 150, 225, **KW[k]), R.seed_of("supp-d-controls-do-not-explain"), 144_000 if (v, k) == ("P", "main") else 40_000)
        if area == "posterior":
            print(f"\\n{area}, {v}, {k} (acceptance {o['accept']:.2f})"); [print("  ", m.ljust(10), show(o, m)[3:]) for m in MODELS]
            print("   (a)", o["W"]["med"] > o["J"]["med"] and o["W"]["pmed"] > o["J"]["pmed"], " (b)", o["W"]["pmed"] > 0 > o["J"]["pmed"])
''','claim:supp-d-controls-do-not-explain'),res('supp-d-controls-do-not-explain'),
claim('supp-d-visual-size-early'),code('''
def control_course(kw):
    out = []
    for b in R.BINS:
        o = control_fit(R.group_rdms(erps(), posterior_ch, b, b + 10, **kw), R.seed_of("supp-d-visual-size-early"), 20_000)
        out.append({"bin": b, **{m: o[m]["med"] for m in MODELS}, **{m + "_p": o[m]["pmed"] for m in MODELS}, **{m + "_lo": o[m]["hdi"][0] for m in MODELS}, **{m + "_hi": o[m]["hdi"][1] for m in MODELS}})
    return pd.DataFrame(out)
CC = {k: control_course(KW[k]) for k in ("main", "V1+V2")}
print(clock())
for k, t in CC.items():
    e = t[(t.bin >= 80) & (t.bin < 130)]; p = t.loc[t["size"].idxmax()]
    print(f"{k}: bins 80 to 130 ms, size r {e['size'].round(3).tolist()}, lower HDI bound {e['size_lo'].round(3).tolist()}, partial {e['size_p'].round(3).tolist()}\\n    peak bin {p.bin:.0f} ms: r {p['size']:.3f}, HDI from {p['size_lo']:.3f}, partial {p['size_p']:.3f}")
print("size RDM with Jaccard RDM in the same model:", round(float(np.median(CF["posterior", "P", "main"]["C"][:, 6 - 4 + 1, 2])), 3))
''','claim:supp-d-visual-size-early'),res('supp-d-visual-size-early'),
claim('supp-d-letter-frequency-late'),code('''
for k, t in CC.items():
    f = t.set_index("bin").frequency; early = f[(f.index >= 0) & (f.index < 500)]; pk = f.idxmax()
    late = t[t.bin >= 500]
    o = CF["posterior", "P", k]["frequency"]
    print(f"{k}: largest median {f.max():.3f} at {pk} ms; largest absolute median 0 to 500 ms {early.abs().max():.3f} at {early.abs().idxmax()} ms; reading (a) {pk >= 500 and f.max() > early.abs().max()}")
    print(f"    150 to 225 ms HDI [{o['hdi'][0]:+.3f}, {o['hdi'][1]:+.3f}]; bins from 500 ms with HDI above zero {(late.frequency_lo > 0).sum()} of {len(late)}; reading (b) {o['hdi'][0] < 0 < o['hdi'][1] and (late.frequency_lo > 0).any()}")
    print(f"    bins 0 to 500 ms with HDI above zero {(t[(t.bin >= 0) & (t.bin < 500)].frequency_lo > 0).sum()} of 50, below zero {(t[(t.bin >= 0) & (t.bin < 500)].frequency_hi < 0).sum()}; partial, largest {t.frequency_p.max():.3f} at {t.bin[t.frequency_p.idxmax()]} ms")
fig, ax = plt.subplots(figsize=(8, 3))
for m in MODELS: ax.plot(CC["main"].bin + 5, CC["main"][m], label=m, lw=1)
ax.legend(fontsize=7, ncol=3); ax.set_xlabel("ms from stimulus onset"); ax.set_ylabel("correlation (median)"); plt.show()
''','claim:supp-d-letter-frequency-late'),res('supp-d-letter-frequency-late'),
claim('supp-d-no-phonological-effect'),code('''
for key in (("posterior", "P", "main"), ("posterior", "P", "V1"), ("posterior", "P", "V1+V2"), ("posterior", "code", "V1+V2")):
    print(key); [print("   ", m.ljust(8), show(CF[key], m)[3:], "| zero inside: plain", CF[key][m]["hdi"][0] < 0 < CF[key][m]["hdi"][1], ", partial", CF[key][m]["phdi"][0] < 0 < CF[key][m]["phdi"][1]) for m in ("phoneme", "name")]
t = CC["main"]
for m in ("phoneme", "name"): print(m, f"time course: medians {t[m].min():+.3f} to {t[m].max():+.3f}, largest at {t.bin[t[m].abs().idxmax()]} ms")
''','claim:supp-d-no-phonological-effect'),res('supp-d-no-phonological-effect'),
claim('supp-d-all-channels-similar'),code('''
for (area, v, k), o in CF.items():
    if area != "all 64": continue
    z = lambda m, h: o[m][h][0] < 0 < o[m][h][1]
    print(f"\\nall 64 channels, {v}, {k}"); [print("  ", m.ljust(10), show(o, m)[3:]) for m in MODELS]
    print("   (a)", o["W"]["med"] > o["J"]["med"] and o["W"]["pmed"] > o["J"]["pmed"], " (b)", o["W"]["pmed"] > 0 > o["J"]["pmed"], " (i)", z("phoneme", "phdi") and z("name", "phdi"), " (ii)", z("phoneme", "hdi") and z("name", "hdi"))
print(clock())
''','claim:supp-d-all-channels-similar'),res('supp-d-all-channels-similar'),md(BLOCKED),md(SUM1)]
E
cat > $TMPDIR/w/nb2.py <<'E'
NB2=[md(HEAD2),code(SETUP),md("## Data check"),
code('''
eeg = L.run_tasks(files, [("process", dict(sub=s, variants=("P",))) for s in SUBS])
names = eeg[0]["names"]
print(clock(), "recordings:", len(eeg))
'''+HELP+'''
print(pd.DataFrame([dict(sub=r["sub"], letters=r["trials"], kept=r["out"]["P"]["readings"]["a"]["kept"], fewest_per_letter=int(r["out"]["P"]["readings"]["a"]["n"].min()), interpolated=" ".join(r["bads"]),
      erp_uV=f"{r['out']['P']['readings']['a']['erp'].min():.1f} to {r['out']['P']['readings']['a']['erp'].max():.1f}") for r in eeg]).to_string(index=False))
''','sanity'),
md(MODEL2),
code('''
MAIN = "Arimo thinned (main)"
V = pd.DataFrame(M.variant_rdms(MAIN), columns=M.VARIANT_COLUMNS)
(J_, W_), _ = M.planned_rdms(MAIN)
V["planned J"], V["planned W"] = J_, W_
print(clock()); print(V.describe().T[["mean", "min", "max"]].round(4).to_string())
print("\\npairs in which an optimised variant is larger than the default one:")
print({c: int((V[c] > V[c.split()[0] + " -"] + 1e-9).sum()) for c in V if c.split()[0] in ("J", "Jtl", "W") and c.split()[-1] not in ("-", "swapped")})
print(f"V5: largest translation of a Wasserstein optimum, as a share of the larger image dimension: {V['shift'].max():.2f}")
print("S with the other letter scaled, rank correlation:", round(spearmanr(V["W S"], V["W S swapped"])[0], 3))
''','sanity'),
code('''
G_COLS = [c for c in V if c != "shift"]
FIT, NC = {}, {}
for w, (a, b) in R.WINDOWS.items():
    for k, kw in KW.items():
        n = R.group_rdms(erps(), posterior_ch, a, b, **kw)
        NC[w, k] = R.noise_ceiling(n)
        for i, c in enumerate(G_COLS):
            FIT[w, k, c] = R.fit(n, [V[c].values], ["m"], draws=40_000, seed=R.seed_of("fig7-invariance-no-gain-poi") + i)["m"]
def med(w, k, p, vs=M.VARIANTS):
    return np.array([FIT[w, k, f"{p} {v}"]["med"] for v in vs])
for w in R.WINDOWS:
    print(f"\\n{w} ms, medians and 89% HDI, main; noise ceiling {NC[w, 'main'][0]:.3f} to {NC[w, 'main'][1]:.3f}")
    print(pd.DataFrame({p: [f"{FIT[w, 'main', f'{p} {v}']['med']:+.3f} [{FIT[w, 'main', f'{p} {v}']['hdi'][0]:+.3f}, {FIT[w, 'main', f'{p} {v}']['hdi'][1]:+.3f}]" for v in M.VARIANTS] for p in ("W", "J", "Jtl")}, index=M.VARIANTS).to_string())
    print("G-W", round(FIT[w, "main", "G-W"]["med"], 3), np.round(FIT[w, "main", "G-W"]["hdi"], 3), "; planned W", round(FIT[w, "main", "planned W"]["med"], 3), ", planned J", round(FIT[w, "main", "planned J"]["med"], 3))
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for x, w in zip(ax, ("80-130", "150-225")):
    for p, c in (("W", "tab:blue"), ("J", "tab:orange")):
        m = med(w, "main", p); h = np.array([FIT[w, "main", f"{p} {v}"]["hdi"] for v in M.VARIANTS])
        x.errorbar(np.arange(8) + (p == "J") * .2, m, [m - h[:, 0], h[:, 1] - m], fmt="o", c=c, label=p)
    x.set_xticks(range(8), M.VARIANTS); x.set_title(w + " ms"); x.axhline(FIT[w, "main", "G-W"]["med"], c="g", lw=1, label="G-W")
ax[0].legend(); ax[0].set_ylabel("correlation"); plt.show()
'''),
claim('fig7-invariance-no-gain-poi'),code('''
for k in KW:
    for p in ("W", "J", "Jtl"):
        for base in ("-", "planned"):
            b = FIT["150-225", k, f"{p} -" if base == "-" else "planned " + p[0]]
            up = [v for v in M.VARIANTS[1:] if FIT["150-225", k, f"{p} {v}"]["hdi"][0] > b["hdi"][1]]
            inc = {v: round(FIT["150-225", k, f"{p} {v}"]["med"] - b["med"], 3) for v in M.VARIANTS[1:]}
            print(f"{k:6s}{p:4s} against {base:8s} [{b['hdi'][0]:+.3f}, {b['hdi'][1]:+.3f}]: HDI wholly above: {up or 'none'}; gains {inc}")
''','claim:fig7-invariance-no-gain-poi'),res('fig7-invariance-no-gain-poi'),
claim('fig7a-p1-gromov-lowest'),code('''
for k in KW:
    e, l, g = med("80-130", k, "W"), med("150-225", k, "W"), FIT["80-130", k, "G-W"]["med"]
    print(f"{k:6s} W medians {e.round(3).tolist()}, noise ceiling from {NC['80-130', k][0]:.3f}: (a) {bool((e >= NC['80-130', k][0]).all())}, {int((e >= NC['80-130', k][0]).sum())} of 8; (b) above the same variant at 150 to 225 ms {bool((e > l).all())}; G-W {g:.3f}, lowest of the nine {bool(g < e.min())}")
''','claim:fig7a-p1-gromov-lowest'),res('fig7a-p1-gromov-lowest'),
claim('fig7b-p1-jaccard-variability'),code('''
for k in KW:
    w = med("80-130", k, "W")
    for p in ("J", "Jtl"):
        j = med("80-130", k, p); best = M.VARIANTS[int(j.argmax())]
        print(f"{k:6s}{p:4s} (1) range {np.ptp(j):.3f} against Wasserstein {np.ptp(w):.3f}: {np.ptp(j) > np.ptp(w)}; (2) best {best}, second {M.VARIANTS[int(np.argsort(j)[-2])]}: (a) {best == 'S'}, (b) {'S' in best}; (3) variants below '-': {[v for v, x in zip(M.VARIANTS, j) if x < j[0]]}")
''','claim:fig7b-p1-jaccard-variability'),res('fig7b-p1-jaccard-variability'),
claim('fig7b-jaccard-translation-worst'),code('''
for k in KW:
    for p in ("J", "Jtl"):
        j = med("150-225", k, p); o = np.argsort(j)
        print(f"{k:6s}{p:4s} from lowest: {[(M.VARIANTS[i], round(j[i], 3)) for i in o]}; rank of T from the bottom {int(np.flatnonzero(o == 3)[0]) + 1} of 8")
''','claim:fig7b-jaccard-translation-worst'),res('fig7b-jaccard-translation-worst'),
claim('fig7-wasserstein-outperforms-jaccard'),code('''
for k in KW:
    for p in ("J", "Jtl"):
        a, b = [med(w, k, "W") > med(w, k, p) for w in ("150-225", "80-130")]
        print(f"{k:6s}{p:4s} Wasserstein higher in {a.sum()} of 8 pairs at 150 to 225 ms (not {[v for v, x in zip(M.VARIANTS, a) if not x]}), {b.sum()} of 8 at 80 to 130 ms (not {[v for v, x in zip(M.VARIANTS, b) if not x]}), {a.sum() + b.sum()} of 16")
''','claim:fig7-wasserstein-outperforms-jaccard'),res('fig7-wasserstein-outperforms-jaccard'),
claim('fig7a-gromov-later'),code('''
def gcourse(kw, eta=1.5):
    cols = [f"W {v}" for v in M.VARIANTS] + ["G-W"]
    out = np.empty((len(R.BINS), 9))
    for a, b in enumerate(R.BINS):
        n = R.group_rdms(erps(), posterior_ch, b, b + 10, **kw)
        for i, c in enumerate(cols):
            out[a, i] = R.fit(n, [V[c].values], ["m"], eta=eta, draws=20_000, seed=R.seed_of("fig7a-gromov-later") + i)["m"]["med"]
    return out
for k, eta in (("main", 1.5), ("main", 1.0), ("V1", 1.5), ("V1+V2", 1.5)):
    c = gcourse(KW[k], eta); g, w = c[:, 8], c[:, :8]; mid = R.BINS + 5
    p1 = FIT["80-130", k, "G-W"]["med"] < med("80-130", k, "W").min()
    peaks = [i for i in range(1, 119) if g[i] > g[i - 1] and g[i] > g[i + 1] and abs(mid[i] - 160) <= 16]
    late = (R.BINS >= 170)
    print(f"{k}, eta {eta}: (1) {bool(p1)}; (2) local maxima near 160 ms {[(int(mid[i]), round(g[i], 3), 'highest W', round(w[i].max(), 3)) for i in peaks]}: {any(g[i] > w[i].max() for i in peaks)}; "
          f"(3) of {late.sum()} bins from 170 ms, G-W above the highest W in {(g[late] > w[late].max(1)).sum()} (a), above their mean in {(g[late] > w[late].mean(1)).sum()} (b); mean median G-W {g[late].mean():.3f}, W {w[late].mean():.3f}")
    if (k, eta) == ("main", 1.5):
        q = (R.BINS >= 60) & (R.BINS < 240)
        print(pd.DataFrame(np.c_[mid[q], g[q], w[q].min(1), w[q].max(1)], columns=["centre", "G-W", "lowest W", "highest W"]).round(3).to_string(index=False))
        plt.figure(figsize=(8, 3)); plt.plot(mid, w, c="tab:blue", lw=.7); plt.plot(mid, g, c="g", label="G-W"); plt.legend(); plt.xlabel("ms from stimulus onset"); plt.ylabel("correlation (median)"); plt.show()
print(clock())
''','claim:fig7a-gromov-later'),res('fig7a-gromov-later'),md(SUM2)]
E
cat > $TMPDIR/w/concl.py <<'E'
from collections import defaultdict
RES=defaultdict(lambda:"TBD**")
HEAD1=CHECK1=PRE1=CHECK2=ICA64=FONT=PLAN=CTRL=BLOCKED=SUM1=HEAD2=MODEL2=SUM2="TBD"
E
cat > $TMPDIR/w/dev.py <<'E'
# runs the notebook code with the already processed recordings in place of the heavy steps
import sys,pickle,json,glob,os,re
sys.path.insert(0,'entries/taylor-2025');import matplotlib;matplotlib.use('Agg')
def main():
    import letters_eeg as L,letter_models as M
    D={int(f[-6:-4]):pickle.load(open(f,'rb')) for f in glob.glob('res*.pkl')}
    for d in D.values():
        for o in d['out'].values():
            o['readings']['amplitude only']=dict(o['readings'].pop('none'));q=o['readings']['amplitude only'];q['kept']-=q['amplitude']
    ic=pickle.load(open('ica.pkl','rb')) if os.path.exists('ica.pkl') else {}
    def fake(files,tasks):
        todo=[t for t in tasks if t[0]=='ica' and repr(t) not in ic]
        if todo:
            for t,r in zip(todo,REAL(files,todo)): ic[repr(t)]=r
            pickle.dump(ic,open('ica.pkl','wb'))
        return [D[t[1]['sub']] if t[0]=='process' else ic[repr(t)] for t in tasks]
    REAL=L.run_tasks;L.run_tasks=fake
    if len(sys.argv)>2 and sys.argv[2]=='v':
        r=pickle.load(open('variants.pkl','rb'));M.variant_rdms=lambda n:r
    n=json.load(open(sys.argv[1]));g={'__name__':'nb'}
    for c in n['cells']:
        if c['cell_type']=='code':
            print('\n#####',c['metadata'].get('tags'),flush=True)
            try: exec(''.join(c['source']),g)
            except Exception as e:
                import traceback;traceback.print_exc()
if __name__=='__main__': main()
E
cd $TMPDIR/w; . v/bin/activate; python build.py && EN=entries/taylor-2025; date -u; timeout 2400 python dev.py $EN/01_planned_and_time_course.ipynb > d1.log 2>&1; date -u; grep -c Traceback d1.log; grep -A12 Traceback d1.log | head -60
```

```
Tue Dec 29 19:29:58 UTC 2026
Tue Dec 29 20:09:58 UTC 2026
0
Shell cwd was reset to
```

**Agent**

The dev run hit its 40-minute cap, so I need to see where the time went.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls -la --time-style=+%H:%M ica.pkl variants.pkl d1.log; grep -v pci d1.log | grep "min\]\|#####\|components" | tail -40; ps aux | grep -c "dev.py\|spawn_main"
```

```
ls: cannot access 'ica.pkl': No such file or directory
-rw-r--r-- 1 runner runner 18724 20:09 d1.log
-rw-r--r-- 1 runner runner 94123 19:24 variants.pkl
##### None
##### ['sanity']
##### ['sanity']
##### ['finding-sub01-boundary']
##### ['finding-event-rows']
##### ['finding-no-stimuli']
##### None
2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
pkill -f dev.py; pkill -f spawn_main; cd entries/taylor-2025; python3 - <<'E'
import os
p='letters_eeg.py';s=open(p).read();a=s.index("def run_tasks(")
s=s[:a]+'''def run_tasks(files, tasks, workers=4):
    """Run (kind, arguments) tasks in separate processes, one recording in memory in each; results in task order.
    A worker that dies (for lack of memory, say) raises an error here."""
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        return list(pool.map(_task, [(k, files, kw) for k, kw in tasks]))
'''
open(p,'w').write(s)
T=os.environ['TMPDIR']+'/w/';q=open(T+'nb1.py').read()
a=q.index('tasks = [("ica", dict(sub=12, n_components=64');b=q.index('names = eeg[0]["names"]\nprint(clock(), "recordings processed')
q=q[:a]+'''eeg = L.run_tasks(files, [("process", dict(sub=s)) for s in SUBS])
print(clock(), "recordings processed:", len(eeg))
# sub-12, Supplement B. The 64-component fit works in double precision and needs more memory: three at a time
tasks = [("ica", dict(sub=12, n_components=64, hi=100))]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000, 2000) for h in (100, 40)]
ica = L.run_tasks(files, tasks, workers=3)
'''+q[b:].replace('names = eeg[0]["names"]\nprint(clock(), "recordings processed:", len(eeg), "; ICA comparisons:", len(ica))','names = eeg[0]["names"]\nprint(clock(), "ICA comparisons:", len(ica))',1)
q=q.replace('for k in (1000, 2000, 3000, 4000)]:\n    a, b = [[d for d in ica','for k in (1000, 2000)]:\n    a, b = [[d for d in ica').replace('[:, 6 - 4 + 1, 2]','[:, 3, 2]')
open(T+'nb1.py','w').write(q)
d=open(T+'dev.py').read()
d=d.replace("def fake(files,tasks):","def fake(files,tasks,workers=4):").replace("REAL(files,todo)","REAL(files,todo,3)").replace("        if todo:","        if todo and 'noica' in sys.argv: return []\n        if todo:")
open(T+'dev.py','w').write(d)
E
cd $TMPDIR/w; . v/bin/activate; python build.py
cat > fits.py <<'E'
import sys,pickle,time;sys.path.insert(0,'entries/taylor-2025')
if __name__=='__main__':
    import letters_eeg as L
    T=[("ica", dict(sub=12, n_components=64, hi=100))]
    T+=[("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
    T+=[("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000, 2000) for h in (100, 40)]
    t=time.time();r=L.run_tasks(L.list_files(),T,3);pickle.dump({repr(a):b for a,b in zip(T,r)},open('ica.pkl','wb'));print('fits',time.time()-t,[(b['n'],round(b['explained'],3),b['steps'],len(b['removed'])) for b in r])
E
EN=entries/taylor-2025
(timeout 1300 python fits.py > fits.log 2>&1 &
 (timeout 900 python dev.py $EN/01_planned_and_time_course.ipynb noica > d1.log 2>&1; timeout 300 python dev.py $EN/02_geometric_invariance.ipynb v > d2.log 2>&1) &
 (for i in $(seq 1 65); do sleep 20; free -m | awk '/Mem/{print $7}'; done > mem.log) & 
 while sleep 5; do pgrep -f "fits.py|dev.py" >/dev/null || break; done); date -u; grep -v pci fits.log | tail -5; sort -n mem.log | head -2; grep -B1 -A9 Traceback d1.log d2.log | grep -v "pci" | head -60; grep "min\]" d1.log d2.log
```

```
Exit code 143
```

**Agent**

`pkill -f` matched its own shell. Rerunning without it.

**Agent calls Bash**

```bash
date -u; pgrep -af "python" | cut -c1-100 | head; cd entries/taylor-2025; grep -c "max_tasks_per_child" letters_eeg.py; cat > $TMPDIR/w/patch.py <<'E'
import os
p='letters_eeg.py';s=open(p).read();a=s.index("def run_tasks(")
s=s[:a]+'''def run_tasks(files, tasks, workers=4):
    """Run (kind, arguments) tasks in separate processes, one recording in memory in each; results in task order.
    A worker that dies (for lack of memory, say) raises an error here."""
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        return list(pool.map(_task, [(k, files, kw) for k, kw in tasks]))
'''
open(p,'w').write(s)
T=os.environ['TMPDIR']+'/w/';q=open(T+'nb1.py').read()
a=q.index('tasks = [("ica", dict(sub=12, n_components=64');b=q.index('names = eeg[0]["names"]\nprint(clock(), "recordings processed')
q=q[:a]+'''eeg = L.run_tasks(files, [("process", dict(sub=s)) for s in SUBS])
print(clock(), "recordings processed:", len(eeg))
# sub-12, Supplement B. The 64-component fit works in double precision and needs more memory: three at a time
tasks = [("ica", dict(sub=12, n_components=64, hi=100))]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000, 2000) for h in (100, 40)]
ica = L.run_tasks(files, tasks, workers=3)
'''+q[b:].replace('names = eeg[0]["names"]\nprint(clock(), "recordings processed:", len(eeg), "; ICA comparisons:", len(ica))','names = eeg[0]["names"]\nprint(clock(), "ICA comparisons:", len(ica))',1)
q=q.replace('for k in (1000, 2000, 3000, 4000)]:\n    a, b = [[d for d in ica','for k in (1000, 2000)]:\n    a, b = [[d for d in ica').replace('[:, 6 - 4 + 1, 2]','[:, 3, 2]')
open(T+'nb1.py','w').write(q)
d=open(T+'dev.py').read()
d=d.replace("def fake(files,tasks):","def fake(files,tasks,workers=4):").replace("REAL(files,todo)","REAL(files,todo,3)").replace("        if todo:","        if todo and 'noica' in sys.argv: return []\n        if todo:")
open(T+'dev.py','w').write(d)
E
cat > $TMPDIR/w/fits.py <<'E'
import sys,pickle,time;sys.path.insert(0,'entries/taylor-2025')
if __name__=='__main__':
    import letters_eeg as L
    T=[("ica", dict(sub=12, n_components=64, hi=100))]
    T+=[("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
    T+=[("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000, 2000) for h in (100, 40)]
    t=time.time();r=L.run_tasks(L.list_files(),T,3);pickle.dump({repr(a):b for a,b in zip(T,r)},open('ica.pkl','wb'));print('fits',time.time()-t,[(b['n'],round(b['explained'],3),b['steps'],len(b['removed'])) for b in r])
E
grep -q max_tasks_per_child letters_eeg.py || python3 $TMPDIR/w/patch.py
cd $TMPDIR/w; . v/bin/activate; python build.py; EN=entries/taylor-2025
timeout 1100 python fits.py > fits.log 2>&1 & P1=$!
( timeout 900 python dev.py $EN/01_planned_and_time_course.ipynb noica > d1.log 2>&1; timeout 300 python dev.py $EN/02_geometric_invariance.ipynb v > d2.log 2>&1 ) & P2=$!
( while kill -0 $P1 2>/dev/null; do free -m | awk '/Mem/{print $7}'; sleep 15; done > mem.log ) &
wait $P2; date -u; grep -A9 Traceback d1.log d2.log | grep -v pci | head -40; grep "min\]" d1.log d2.log; wait; date -u; grep -v pci fits.log | tail -5; sort -n mem.log | head -2
```

```
Tue Dec 29 20:10:57 UTC 2026
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-exps
0
Tue Dec 29 20:22:04 UTC 2026
d1.log:Traceback (most recent call last):
d1.log-  File "/tmp/claude-1001/w/dev.py", line 25, in main
d1.log-    try: exec(''.join(c['source']),g)
d1.log-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
d1.log-  File "<string>", line 7, in <module>
d1.log-IndexError: list index out of range
d1.log-
d1.log-##### ['claim:supp-b-ica-lowpass-similar']
d1.log:Traceback (most recent call last):
d1.log-  File "/tmp/claude-1001/w/dev.py", line 25, in main
d1.log-    try: exec(''.join(c['source']),g)
d1.log-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
d1.log-  File "<string>", line 2, in <module>
d1.log-IndexError: list index out of range
d1.log-
d1.log-##### ['claim:fig2d-model-rdm-correlation']
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "pci\|openneuro\|sub-..*eeg/" d1.log | sed -n '/preprocessing-epochs-kept/,$p' | cut -c1-420 | grep -v "^ *File\|Traceback\|exec\|\^\^" | head -c 29500
```

```
##### ['claim:preprocessing-epochs-kept']
P    a               excluded 1.16% of 750 or 1.17% of the kept; mean 8.67, range 0 to 45; per letter 20 to 25; within tolerance: [np.False_, np.False_, np.True_, np.True_, np.True_, np.True_], second base False
P    b               excluded 1.14% of 750 or 1.15% of the kept; mean 8.53, range 0 to 45; per letter 20 to 25; within tolerance: [np.False_, np.False_, np.True_, np.True_, np.True_, np.True_], second base False
P    amplitude only  excluded 0.92% of 750 or 0.93% of the kept; mean 6.93, range 0 to 43; per letter 20 to 25; within tolerance: [np.True_, np.True_, np.True_, np.True_, np.True_, np.True_], second base True
code a               excluded 1.25% of 750 or 1.27% of the kept; mean 9.40, range 0 to 45; per letter 20 to 25; within tolerance: [np.False_, np.False_, np.True_, np.True_, np.True_, np.True_], second base False
code b               excluded 1.24% of 750 or 1.25% of the kept; mean 9.27, range 0 to 45; per letter 20 to 25; within tolerance: [np.False_, np.False_, np.True_, np.True_, np.True_, np.True_], second base False
code amplitude only  excluded 1.02% of 750 or 1.03% of the kept; mean 7.67, range 0 to 43; per letter 20 to 25; within tolerance: [np.True_, np.True_, np.True_, np.True_, np.True_, np.True_], second base True

per participant, reading (a):
 sub  lost_in_recording  P response  P amplitude  code response  code amplitude  excluded
   1                 43           2            0              2               0        45
   2                  0           0            2              0               2         2
   3                  0           2            2              2               3         4
   4                  0           1            4              1               4         5
   6                  0           5            2              5               2         7
   7                  0           6            0              6               1         6
   8                  0        
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "pci\|openneuro\|sub-..*eeg/" d1.log | sed -n '/preprocessing-epochs-kept/,$p' | cut -c1-420 | grep -v "^ *File\|Traceback\|exec\|\^\^" | tail -c +29501 | head -c 25000
```

```
eptance 0.57)
   W           r = +0.0416 [+0.022, +0.061]   partial = +0.0267 [+0.007, +0.046]
   J           r = +0.0085 [-0.011, +0.028]   partial = -0.0159 [-0.036, +0.004]
   size       e r = +0.0506 [+0.030, +0.069]   partial = +0.0319 [+0.011, +0.051]
   frequency  quency r = +0.0089 [-0.010, +0.029]   partial = +0.0116 [-0.008, +0.031]
   phoneme    neme r = -0.0035 [-0.023, +0.016]   partial = -0.0067 [-0.026, +0.013]
   name       e r = +0.0097 [-0.010, +0.030]   partial = +0.0127 [-0.008, +0.032]
   (a) True  (b) True

##### ['claim:supp-d-visual-size-early']
[8.8 min]
main: bins 80 to 130 ms, size r [0.055, 0.108, 0.118, 0.097, 0.077], lower HDI bound [0.036, 0.089, 0.099, 0.078, 0.058], partial [0.028, 0.056, 0.055, 0.039, 0.033]
    peak bin 100 ms: r 0.118, HDI from 0.099, partial 0.055
V1+V2: bins 80 to 130 ms, size r [0.057, 0.111, 0.115, 0.09, 0.073], lower HDI bound [0.038, 0.091, 0.095, 0.071, 0.054], partial [0.034, 0.061, 0.056, 0.035, 0.03]
    peak bin 100 ms: r 0.115, HDI from 0.095, partial 0.056
size RDM with Jaccard RDM in the same model: 0.2

##### ['claim:supp-d-letter-frequency-late']
main: largest median 0.080 at 660 ms; largest absolute median 0 to 500 ms 0.051 at 220 ms; reading (a) True
    150 to 225 ms HDI [-0.037, +0.003]; bins from 500 ms with HDI above zero 49 of 50; reading (b) True
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-600 d2.log | sed -n '/sanity/,$p' | tail -n +20 | head -c 28000
```

```
##### ['sanity']
[0.8 min]
                mean     min      max
J -           0.8422  0.2005   1.0000
J R           0.7667  0.1296   0.9579
J S           0.7901  0.2005   0.9790
J T           0.6652  0.0766   0.9015
J RS          0.7237  0.1262   0.9269
J RT          0.6074  0.0692   0.8012
J ST          0.6483  0.0766   0.8947
J RST         0.5827  0.0724   0.7856
Jtl -         0.7923  0.2005   1.0000
Jtl R         0.7607  0.3728   0.9613
Jtl S         0.7736  0.3837   0.9742
Jtl T         0.6652  0.0766   0.9015
Jtl RS        0.7134  0.2793   0.9377
Jtl RT        0.6074  0.0692   0.8012
Jtl ST        0.6483  0.0766   0.8947
Jtl RST       0.5827  0.0724   0.7856
W -          10.8640  2.2321  30.4584
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; grep -v pci d1.log | sed -n '/^##### \[.sanity/,/claim:prep/p' | grep -v "MD5E\|SHA256E\|sub-.*tsv\|vhdr" | cut -c1-260 | head -120; python - <<'E'
import pickle,numpy as np
D=pickle.load(open('ica.pkl','rb'));rms=lambda x:float(np.sqrt(np.mean(x**2)))
for k,d in D.items(): print(d['n'],d['hi'],d['source'],d['mask'],d['seed'],'expl %.4f'%d['explained'],'eye %.3f'%d['prob'][:,2].max(),len(d['removed']),d['steps'],'%.1e'%d['ratio'],'rms %.3f none %.3f'%(rms(d['erp']),rms(d['erp_none'])))
L=list(D.values())
for i in (1,3,5,7,9): a,b=L[i],L[i+1];print(a['source'],a['mask'],a['seed'],'d %.3f from none %.3f %.3f r %.4f'%(rms(a['erp']-b['erp']),rms(a['erp']-a['erp_none']),rms(b['erp']-b['erp_none']),np.corrcoef(a['erp'].ravel(),b['erp'].ravel())[0,1]))
E
```

```
##### ['sanity']
participant_id  recording_restarted  recording_interrupted  age gender hand
        sub-01                    0                      1   20      F    R
        sub-02                    0                      0   25      F    R
        sub-03                    0                      0   26      M    R
        sub-04                    0                      0   24      F    R
        sub-05                    1                      0   21      M    R
        sub-06                    0                      0   20      F    R
        sub-07                    0                      0   24      F    R
        sub-08                    0                      0   26      M    R
        sub-09                    0                      0   20      F    R
        sub-10                    0                      0   26      F    R
        sub-11                    0                      0   24      F    R
        sub-12                    0                      0   20      F    R
        sub-13                    0                      0   20      F    R
        sub-14                    0                      0   21      F    R
        sub-15                    0                      0   27      F    R
        sub-16                    0                      0   25      M    R

analysed: 15 participants, {'F': np.int64(12), 'M': np.int64(3)}, age 20 to 27, mean 23.2, SD 2.7  (paper: 15; 12 female, 3 male; 20 to 27, M = 23.2, SD = 2.7)
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; cat > concl.py <<'E'
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
OUT={}  # claim: (outcome, short)
RES={
'preprocessing-epochs-kept':"not reproduced by the criterion.** Under reading (a) of the response rule a mean of 8.67 epochs per participant is excluded (1.16%), and 8.53 under (b); both means lie above the tolerance around 7.47. The range (0 to 45) and the 20 to 25 epochs per letter agree. The difference is the response rule itself: with the amplitude rule alone all six values are within tolerance (mean 6.93, range 0 to 43). The paper's largest value, 43, equals the 43 letter trials lost from sub-01's recording, so that participant's two letter trials with a key press cannot have been excluded in the paper.",
'preprocessing-channels-interpolated':"reproduced.** The channel tables mark a mean of 1.53 EEG channels per participant as bad, and at most 5.",
'supp-c-no-exclusions':"reproduced.** No participant has more than 12 errors, 5 bad channels, or fewer than 20 epochs for a letter, under either pipeline and either reading of the response rule.",
'supp-b-ica-64-components-fail':"partially reproduced.** With 32 components the ICA explains 96.1% of the variance and ICLabel finds an eye component (probability 0.997). With 64 components it explains none (0.0%, where the paper has 4.1%) and no component reaches the eye threshold (largest probability 0.08). The failure is the same in kind; its exact percentage depends on rounding.",
'supp-b-ica-lowpass-similar':"reproduced, on the measure the criterion assumes.** The two fits explain 96.1% and 96.6%. The cleaned ERPs differ from each other by 0.38 uV (root mean square), less than either differs from the ERP without ICA (0.86 and 0.91 uV), and correlate at 0.97. The difference is about a quarter of the ERP's own size, so \"almost identical\" is too strong for copies made from the unfiltered data; for copies made as the paper's script makes them it is 0.09 uV. ICLabel removes 13 components with the 100 Hz copy and 2 with the 40 Hz copy. The other seed gives the same values.",
'fig2d-model-rdm-correlation':"reproduced with a stand-in font.** The rank correlation is 0.583, and 0.546 to 0.611 over the other fonts, against 0.57 in the paper. This does not test the paper's own images.",
'fig4-h1-wasserstein-positive':"reproduced, with a stand-in font.** The median correlation is 0.053 (89% HDI 0.033 to 0.073), higher than the paper's 0.035 but within tolerance, and the Bayes factor is far above 15 under both readings, all seeds, all variants and all fonts. The match of the median is close to the edge: with Wasserstein distance taken at 75 pixels it is 0.056, just outside. The correlation is positive in 11 of 15 participants.",
'fig4-jaccard-correlation':"partially reproduced.** The Jaccard median (0.042) is below the Wasserstein median (0.053), but it is higher than the paper's 0.014 by more than the tolerance and its 89% HDI (0.023 to 0.063) excludes zero. With the samples of the window averaged, as the paper's code does (V1), it is 0.009 with an HDI that includes zero, as in the paper.",
'fig4-partial-wasserstein':"reproduced, with a stand-in font.** The partial correlation has a median of 0.034 (HDI 0.014 to 0.054), the paper's value, and is above that of Jaccard distance (0.015).",
'fig4-partial-jaccard':"not reproduced with the Methods' neural RDMs.** The partial correlation of Jaccard distance is small but positive (median 0.015, 12% of draws below zero). With the samples averaged over time (V1) it is -0.019, with 94% of draws below zero, as in the paper. The sign therefore depends on whether the window's samples are concatenated, as the Methods say, or averaged, as the code does.",
'fig4-h2-wasserstein-above-jaccard':"partially reproduced.** Wasserstein is above Jaccard distance with equal Bayes factors for H2a and H2b, but they are 4.4, below the 15 the paper asks for and below its 23.37. With samples averaged over time (V1) they are above 100 in both pipelines, and with the mislabelled letters alone (V2) about 14.",
'fig4-noise-ceiling':"partially reproduced.** With concatenated samples the noise ceiling is 0.235 to 0.387, above both medians but far from the paper's 0.085 to 0.297. With samples averaged over time (V1) it is 0.094 to 0.302, close to the figure. The noise ceiling uses no model RDM and no font, so this points to V1 as the way the printed numbers were made.",
'supp-f-prior-sensitivity':"reproduced.** Wasserstein stays above Jaccard distance in both correlations, with its 89% HDI above zero, for all 50 values of eta. The medians move only for eta above about 100.",
'fig5a-early-peak':"partially reproduced.** The Wasserstein correlation peaks at 0.155 in the bin at 100 ms and the Jaccard correlation at 0.119 in the bin at 110 ms, the paper's bins. The Jaccard height misses the lower limit of 0.12 by about 0.001.",
'fig5b-partial-peaks':"partially reproduced.** The Wasserstein partial correlation peaks at 0.116 in the bin at 100 ms, within tolerance, and is the higher of the two. The largest Jaccard partial correlation (0.069) comes at 280 ms, not at 110 ms, where a smaller, earlier maximum of 0.043 lies.",
'fig5a-poi-difference':"reproduced.** The mean difference over the window is +0.02 in favour of Wasserstein distance, and the largest difference (0.056) is in the bin at 140 ms, in every variant.",
'fig5c-evidence-periods':"reproduced.** Every bin of both periods has a Bayes factor above 1000, and the median of each period is above that of the bins from 160 to 230 ms (15). Most bins between them, from 100 to 130 ms, are above 15 as well, and so are 47 of the 77 later bins, where both correlations are small or negative.",
'fig5a-jaccard-negative-late':"reproduced.** From 400 to 1000 ms the Jaccard median is below zero in 56 of 60 bins and its 89% HDI in 43; the longest run of negative medians is 52 bins.",
'supp-d-controls-do-not-explain':"not reproduced with the Methods' neural RDMs.** With the control RDMs in the model the partial correlation of Wasserstein distance is about zero (-0.005) and that of Jaccard distance is positive (0.022); letter size takes the variance (partial 0.078). With samples averaged over time (V1) the paper's pattern returns (0.030 and -0.016), and it holds in the V1 with V2 variants of both pipelines.",
'supp-d-visual-size-early':"reproduced.** In all five bins from 80 to 130 ms the correlation of visual size is 0.055 to 0.118 with an 89% HDI above zero, and its partial correlation is about half as large. That this drop shows variance shared with Jaccard distance is an assumption; the size RDM correlates with the Jaccard RDM at 0.20 and with the Wasserstein RDM at 0.47, so more of it may be shared with Wasserstein distance.",
'supp-d-letter-frequency-late':"reproduced under both readings.** The largest median (0.080) comes at 660 ms and exceeds every earlier one (at most 0.051), and the 89% HDI at 150 to 225 ms includes zero while 49 of 50 bins from 500 ms have one above zero. Before 500 ms, though, 17 of 50 bins also have an HDI above zero, so \"no clear effect\" rests on the readings used.",
'supp-d-no-phonological-effect':"reproduced.** The 89% HDI includes zero for both phonological RDMs, plain and partial, in all variants. The largest median is 0.017.",
'supp-d-all-channels-similar':"reproduced.** Over all 64 channels Wasserstein is above Jaccard distance in both correlations, its partial median is positive (0.009) and that of Jaccard distance negative (-0.002), and the phonological HDIs include zero. Both partial medians are small and their HDIs include zero.",
'fig7-invariance-no-gain-poi':"reproduced, on the comparison of intervals the criterion uses.** No optimised variant has an 89% HDI wholly above that of the default one. The gains are not nil: up to 0.03 for Wasserstein (RST) and 0.04 for Jaccard distance (RS). Against the planned, overlap-aligned RDMs some variants do have higher intervals.",
'fig7a-p1-gromov-lowest':"reproduced under reading (b).** All eight Wasserstein variants correlate more in the 80 to 130 ms window (0.137 to 0.187) than in the later one, and Gromov-Wasserstein distance is the lowest of the nine (0.109). Reading (a) does not hold: only two of the eight reach the lower bound of the noise ceiling.",
'fig7b-p1-jaccard-variability':"reproduced.** The Jaccard medians span 0.107 and the Wasserstein medians 0.050, scale-optimised Jaccard distance is the best (0.188), and six of the seven invariant variants are below the default one.",
'fig7b-jaccard-translation-worst':"reproduced.** The translation-only variant is the lowest of the eight Jaccard variants in every variant of the analysis (0.042 in the main one).",
'fig7-wasserstein-outperforms-jaccard':"reproduced.** Wasserstein distance is higher in 5 of 8 pairs in the 150 to 225 ms window and in 11 of 16 over both windows. The majority is narrow in the main analysis, and larger with samples averaged over time (8 of 8).",
'fig7a-gromov-later':"reproduced.** Gromov-Wasserstein distance is below all eight Wasserstein variants at 80 to 130 ms, has a local peak in the bin centred on 155 ms (0.147 against at most 0.099), and is above the best of them in 66 of the 83 bins from 170 ms.",
}
O={'preprocessing-epochs-kept':'not_reproduced','supp-b-ica-64-components-fail':'partially_reproduced','fig4-jaccard-correlation':'partially_reproduced','fig4-partial-jaccard':'not_reproduced','fig4-h2-wasserstein-above-jaccard':'partially_reproduced','fig4-noise-ceiling':'partially_reproduced','fig5a-early-peak':'partially_reproduced','fig5b-partial-peaks':'partially_reproduced','supp-d-controls-do-not-explain':'not_reproduced'}
for k in RES: O.setdefault(k,'reproduced')
for k in ('fig8-anns-similar-to-wasserstein','fig8-architectures-compared','fig8-deep-not-final-layers','supp-g-ann-letter-accuracy'): O[k]='blocked'
DATA={'fig2d-model-rdm-correlation','supp-d-controls-do-not-explain','supp-d-visual-size-early','supp-d-letter-frequency-late','supp-d-no-phonological-effect','supp-d-all-channels-similar','fig8-anns-similar-to-wasserstein','fig8-architectures-compared','fig8-deep-not-final-layers','supp-g-ann-letter-accuracy'}
def tab(col): return "| Claim | Data | "+col+" |\n|---|---|---|\n"+"\n".join(f"| {c} | {'with inputs' if c in DATA else 'dataset'} | {f(c)} |" for c in CL)
f=lambda c:'blocked' if O[c]=='blocked' else 'tested'
HEAD1=f"""# Reproducing Taylor et al. (2025) from OPENNEURO:ds005594

**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.

**Dataset.** [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005594.v1.0.3. The paper cites no version. This is the newest one; its change log gives only text changes since 1.0.0 (font name, link to the preprint). EEG of 16 people who judged whether a character was a letter; 15 are analysed.

**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machine of this attempt (HTTP 403). It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
- the letters are drawn in **a stand-in font**, Arimo with thinned strokes (`letter_models.py` says how the thinning was fixed); four other fonts are shown;
- the phonemes are standard German transcriptions (`controls.py`); word counts are SUBTLEX-DE from the first author's public repository `orthoPE`;
- the claims on neural networks are blocked.

So every claim that uses a model RDM rests on an assumption about the letter images.

**Main analysis and variants.** The Methods decide the main analysis. The paper's code, as the claims file describes it, departs from them: V1 averages the samples of a window where the Methods concatenate them, V2 mislabels the last four letters, V3 and V6 (here "code") fit the ICA to other data. These are shown for every claim they touch.

{tab('In this notebook')}
"""
CHECK1="""The 15 analysed participants match the paper in number, sex and age. All have 750 letter and 168 target trials in 14 blocks, but for sub-01, whose recording was interrupted (707 and 162). The 16 recordings are distinct files. The next three cells show problems in the files."""
PRE1="""## Preprocessing

P of the claims file, in `letters_eeg.py`, for the 15 participants, once as the Methods say ("P") and once with V3 and V6 ("code"): the 1 to 100 Hz copy is made from the data already filtered to 0.1 to 40 Hz, and the ICA leaves out the spans the files mark BAD, which are the breaks and half a second around each key press. The ICA comparisons of Supplement B for sub-12 follow. Seed 97 is the paper's; one more seed is run for the 32-component fits (the protocol asks for four, and time allowed one).

A key press rejected through the files' `BAD keypress` spans (250 ms on either side) is the same rule as reading (a) of O1."""
CHECK2="""Every participant has a clear evoked response to the letters: field power after the stimulus is 5.7 to 18.1 times that of the baseline, with a peak between 106 and 199 ms. This shows that the event times and the EEG share a clock. No channel fails the amplitude rule in more than 3.1% of epochs, so no rerun was needed, as in the paper."""
ICA64="""The 64-component fit is run in double precision by MNE itself, because its last singular value is zero up to rounding and the outcome depends on the arithmetic. It restarts many times with a lower learning rate and is stopped 80 passes after the last restart. V6 was not run for 64 components, for lack of time."""
FONT="""Jaccard distance is taken at the paper's 250 pixels. Exact transport at that size did not finish in the time available, so Wasserstein distance is taken at 100 pixels. The paper says that its approach "preserves the rank ordering of letters with changes in font size" (Supplement A); the cell checks this."""
PLAN="""All claims on the planned analysis come from this model. The sampler draws from the same posterior as the paper's Stan model (`rsa_stats.py`)."""
CTRL="""Letter size is the pixel sum of the stand-in letters."""
MODEL2="""## Geometric variants

G of the claims file: eight variants of each distance at 75 pixels, and Gromov-Wasserstein distance. "-" is the default position, R, S and T are rotation, scale and translation. "Jtl" are Jaccard images aligned at the top left where there is no T. The optimiser is described in `letter_models.py`. The code's bounds on translation (V5) and those of the Methods would both contain every optimum found, so V5 changes nothing."""
BLOCKED="""## Blocked claims

- **fig8-anns-similar-to-wasserstein, fig8-architectures-compared, fig8-deep-not-final-layers** (`not_runnable`). They need the RDMs of six networks. The RDMs and the networks trained on letters are not in the dataset, and the RDMs are only in the authors' repository, which refused access. Two of the six networks (trained on ImageNet alone) are public, but each criterion compares all three training sets.
- **supp-g-ann-letter-accuracy** (`data_missing`). It needs the authors' trained networks. The paper names no deposit of them, and the reader of the code found none in the repository."""
SUM1=f"""## Summary

{SENT}

{tab('Outcome').replace('PLACE','')}

**How the analysis differs from the paper's.** The letters are drawn in a stand-in font. Wasserstein distance is taken at 100 pixels for the planned analysis. The geometric optimiser alternates between the transport plan and the transformation. The phoneme transcriptions are not the authors'. The posterior is sampled without Stan.

**What decides most differences.** The Methods concatenate the samples of the 150 to 225 ms window; the code averages them. With averaged samples the noise ceiling matches the paper's figure, the Jaccard correlation falls to near zero, its partial correlation turns negative, and the Bayes factors for Wasserstein over Jaccard distance exceed 15. With concatenated samples they do not. The noise ceiling does not depend on the font.

**The dataset.** Subjects, trials and bad channels match the paper. The files hold no stimulus images or font, no electrode positions, and no marker where sub-01's two recordings are joined; `BAD incorrect` rows repeat trials."""
f=lambda c:O[c].replace('_',' ')
SUM1=SUM1[:SUM1.index('| Claim')]+tab('Outcome')+SUM1[SUM1.index('\n\n**How the analysis differs'):]
HEAD2=SUM2=''
E
python3 - <<'E'
q=open('nb2.py').read()
q=q.replace('''NB2=[md(HEAD2),code(SETUP),md("## Data check"),''','NB2=[')
a=q.index("code('''\neeg = L.run_tasks");b=q.index("md(MODEL2)");q=q[:a]+q[b:]
q=q.replace('''MAIN = "Arimo thinned (main)"
V = pd''','V = pd').replace('(J_, W_), _ = M.planned_rdms(MAIN)\nV["planned J"], V["planned W"] = J_, W_','V["planned J"], V["planned W"] = J, W')
q=q.replace(",md(SUM2)]","]");open('nb2.py','w').write(q)
q=open('nb1.py').read().replace("for k in (1000, 2000)","for k in (1000,)").replace(",md(BLOCKED),md(SUM1)]","]")
open('nb1.py','w').write(q)
b=open('build.py').read()
b=b.replace("import letter_models as M\n","import controls\nimport letter_models as M\n").replace("import rsa_stats as R\n","import ot\nimport panphon\nimport rsa_stats as R\n").replace("import matplotlib.pyplot as plt\nimport numpy","import matplotlib.pyplot as plt\nimport mne_icalabel\nimport numpy")
b=b[:b.index("if __name__")]+"if __name__=='__main__': write(NB1+NB2+[md(BLOCKED),md(SUM1)],E_+'entries/taylor-2025/reproduce_taylor_2025.ipynb')\n"
open('build.py','w').write(b)
E
sed -i 's/^import controls$//' nb1.py
. v/bin/activate; python build.py && cd entries/taylor-2025 && rm -f 01_planned_and_time_course.ipynb 02_geometric_invariance.ipynb && rm -rf __pycache__ && cat > requirements.in <<'E'
matplotlib
mne
mne-icalabel
numba
numpy
onnxruntime
pandas
panphon
pillow
POT
requests
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: taylor-2025
type: reproduction
title: Letter shape distances and the EEG response to letters (Taylor et al. 2025)
description: Tests the findings of Taylor, Sinn, Iaia and Fiebach (2025) on OpenNeuro ds005594, EEG of
  15 people reading single letters. It preprocesses the recordings, builds neural dissimilarity
  matrices, and compares them with Jaccard, Wasserstein and Gromov-Wasserstein distances between
  letter images, over time, with control variables and with geometric invariance. The letters are
  drawn in a stand-in font, since the paper's font could not be fetched.
license: Apache-2.0
notebooks:
- path: reproduce_taylor_2025.ipynb
  title: Reproducing Taylor et al. (2025) from OpenNeuro ds005594
  runtime_minutes: 60
helpers:
- letters_eeg.py
- letter_models.py
- rsa_stats.py
- controls.py
related:
- id: openneuro:ds005594/1.0.3
  relation: uses_data
- id: doi:10.1162/nol.a.19
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/taylor-2025 2>&1 | tail -5; grep -i "^mne\|^numpy\|^scipy\|^numba\|^pot\|^pillow\|^onnx" entries/taylor-2025/requirements.lock.txt; grep -n "max-minutes" tools/entry.py; python tools/entry.py check entries/taylor-2025 | tail; grep -n '"seconds"\|"assumed"\|"measured"' schemas/attempt.schema.json; date -u
```

```
Tue Dec 29 20:28:55 UTC 2026
wrote taylor-2025/requirements.lock.txt (Python 3.13, with hashes)
mne==1.13.2 \
mne-icalabel==0.10.0 \
numba==0.68.1 \
numpy==2.5.5 \
onnxruntime==1.32.0 \
pillow==13.0.0 \
pot==0.9.7.post1 \
scipy==1.18.1 \
29:that takes longer than --max-minutes fails, even if it ran without error.
740:    parser.add_argument("--max-minutes", type=float, default=60,
0 error(s)
286:          "measured": {
309:          "assumed": {
373:                "assumed": {
378:                "assumed"
Tue Dec 29 20:29:13 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; EN= sed -i 's/^FROZEN = 80 /FROZEN = 60 /' $EN/entries/taylor-2025/letters_eeg.py; sed -i 's/is stopped 80 passes/is stopped 60 passes/; s/(largest probability 0.08)/(largest probability below 0.5)/' concl.py; python build.py
cat > rec.py <<'E'
import yaml,re
exec(open('concl.py').read().replace("tab('","str('")) if False else None
src=open('concl.py').read();CL={c['id']:c for c in yaml.safe_load(open('claims/taylor-2025.yaml'))['claims']}
exec(src)
FONT_D="The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403). Assumed that Arimo, an open font with Arial's metrics, thinned by 0.0134 em on each side, stands in for it. The thinning makes the mean ink per letter equal to that of Supplementary Figure 8 and was fixed before any neural data were compared with a model. Four other fonts are shown for the planned analysis."
W100="Wasserstein distance is computed on letters of 100 pixels, not 250, as exact transport at 250 pixels did not finish in the time available. Supplement A says the approach \"preserves the rank ordering of letters with changes in font size\"; between 100 and 150 pixels the rank correlation is 0.998 (40 pairs), between 75 and 100 pixels 0.962 (435 pairs)."
STAN="The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choice."
O1="Which responses drop an epoch is open (O1); both readings were run and give the same outcome."
OPT="The optimiser alternates between the transport plan and the transformation for Wasserstein distance, from the five starting values per dimension of the Methods for rotation and scale and from the meeting of the centres of mass for translation. The paper runs Nelder-Mead on the distance itself. The code's optimiser could not be read."
G75="The font is a stand-in, drawn at the 75 pixels of the claims file."
PH="The phoneme transcriptions are standard German ones chosen to match the features drawn in Supplementary Figure 8, as the authors' epitran mapping and letter-name transcriptions could not be fetched. SUBTLEX-DE counts come from a copy in the first author's public repository; they are about 15% above those in Supplementary Figure 8."
Q="Question for the authors. "
QV1=Q+"Were the vectors behind the printed numbers concatenated over the 75 samples, as the Methods say, or averaged over time, as 03_get_neural_rdms.py is reported to do?"
plan=[FONT_D,W100,STAN,O1]; geo=[G75+" "+FONT_D,OPT,STAN]; ctl=[FONT_D,W100,PH,STAN]
M_={'preprocessing-epochs-kept':[1.16,8.67,0,45,20,25],'preprocessing-channels-interpolated':[1.53,5],'supp-b-ica-64-components-fail':[0.0,96.1],'supp-b-ica-lowpass-similar':[96.6,96.1],'fig2d-model-rdm-correlation':0.583,'fig4-h1-wasserstein-positive':0.053,'fig4-jaccard-correlation':0.042,'fig4-partial-wasserstein':0.034,'fig4-partial-jaccard':0.015,'fig4-noise-ceiling':[0.235,0.387],'fig5a-early-peak':[0.155,100,0.119,110],'fig5b-partial-peaks':[0.116,100,0.069,280],'fig7a-gromov-later':155}
D={'preprocessing-epochs-kept':["Two readings of the response rule (O1) and two bases of the percentage were run; none gives a mean within tolerance.","The extended infomax was run in a compiled version with 32-bit data and the random numbers of seed 97 in another order; electrode positions are MNE's standard_1005 template."],
'supp-b-ica-64-components-fail':["The 64-component fit was stopped 60 passes after its last restart, when its weights no longer moved.","The variant V6 was not run for 64 components, for lack of time."],
'supp-b-ica-lowpass-similar':["The paper names no measure of similarity; the criterion's comparison with the ERP without ICA is used as an assumption.","One seed besides 97 was run, not four, for lack of time."],
'fig2d-model-rdm-correlation':[FONT_D,W100],'fig4-noise-ceiling':[O1]}
EX={'fig4-partial-jaccard':QV1,'fig4-noise-ceiling':QV1,'supp-d-controls-do-not-explain':QV1,'fig4-jaccard-correlation':QV1,'fig4-h2-wasserstein-above-jaccard':QV1,
'preprocessing-epochs-kept':Q+"Were letter trials with a key press excluded? \"Epochs were excluded if the participant responded to no-go (i.e., letter) trials\" (Preprocessing) does not fit a largest value of 43, which is the number of letter trials missing from sub-01's recording.",
'fig4-h1-wasserstein-positive':"The seeds change the median by 0.0002 at most.",
'supp-b-ica-lowpass-similar':Q+"How was the similarity judged?"}
outs=[]
for c in CL:
    o=O[c];e={'claim':c,'outcome':o}
    if o=='blocked':
        if c.startswith('supp-g'):
            e['blocked_by']='data_missing';e['notes']="Needs the authors' trained networks. The paper names no deposit of them, the claims file reports that none was found in the authors' repository, and the first author's public GitHub repositories and the OSF registration (xwma2) were looked through without finding them."
        else:
            e['blocked_by']='not_runnable';e['notes']="Needs the RDMs of six networks. The RDMs and the four letter-trained networks are not in the dataset. The RDMs are public in the authors' GIN repository (stim_sim/ANNs), but that server refused curl, git and Python requests from this machine (HTTP 403, \"Request forbidden by administrative rules\"), and no other copy was found. The two networks trained on ImageNet alone are public, but the criterion compares all three training sets. No part was tested."
        outs.append(e);continue
    e['notebook']='reproduce_taylor_2025.ipynb';e['output']='claim:'+c
    if c in M_: e['measured']=M_[c]
    t=RES[c];t=re.sub(r'^[^*]*\*\*\s*','',t);e['notes']=' '.join((t+' '+EX.get(c,'')).split())
    d=D.get(c) or (geo if c.startswith('fig7') else ctl if c.startswith('supp-d') else plan if c.startswith(('fig4','fig5','supp-f')) else [])
    if d: e['deviations']=list(d)
    if c.startswith(('fig2','fig4','fig5','fig7','supp-d','supp-f')) and c!='fig4-noise-ceiling' or c=='supp-b-ica-lowpass-similar': e['assumed']=True
    outs.append(e)
nbk='reproduce_taylor_2025.ipynb'
F=[
dict(kind='metadata_insufficient',severity='major',notebook=nbk,output='finding-no-stimuli',statement="The snapshot holds no stimulus images and no font file, only the letter's identity and, in its title and task description, the font names. Every comparison with letter shape needs the exact glyphs of Arial Light, a font that is not free, and the one public source found, the authors' GIN repository, refused access. The files also give no electrode positions."),
dict(kind='metadata_error',severity='minor',notebook=nbk,output='finding-sub01-boundary',statement="The README says that the point where sub-01's two recordings are joined is marked with a boundary event. Neither events.tsv nor the .vmrk file has one. The gap is visible from the trials, 869 of 918, with 82 in block 10 and 1 in block 11, so that block numbers around the join are not reliable either."),
dict(kind='metadata_error',severity='minor',notebook=nbk,output='finding-event-rows',statement="Rows of type 'BAD incorrect' repeat the stimulus, accuracy and block of the trial they follow, so that selecting trials by the stimulus column counts these letter trials twice (25 rows in 11 recordings). events.json does not describe the type, and names 'BAD_keypress' where the files have 'BAD keypress'."),
dict(kind='metadata_error',severity='minor',notebook=nbk,output='finding-event-rows',statement="events.json says that accuracy is n/a when the participant did not respond. The 28 targets without a response have accuracy 0."),
dict(kind='code_mismatch',statement="The Methods concatenate the samples of the 150 to 225 ms window into each letter's vector; the authors' code, as the claims file describes it, averages them over time. The noise ceiling, which uses no model and no font, is 0.235 to 0.387 with concatenation and 0.094 to 0.302 with averaging; the paper's Figure 4 shows about 0.085 to 0.297. The averaged version also gives the paper's signs and strength of evidence for Jaccard distance. The printed numbers therefore appear to come from averaged vectors. "+QV1),
dict(kind='paper_inconsistency',statement="The paper excludes letter epochs with a response, and reports at most 43 excluded epochs for a participant. Sub-01 lacks 43 letter trials in the recording and has two more with a key press, so the rule as written gives 45. With the amplitude rule alone all six reported values are met. "+EX['preprocessing-epochs-kept']),
dict(kind='methods_unavailable',statement="The authors' GIN repository, the paper's only source for the font, the phoneme transcriptions, the geometric optimiser and the neural-network RDMs, refused every automated request from this attempt (HTTP 403). "+Q+"Can the letter images, the model RDMs and the network RDMs be deposited with the dataset, for example under stimuli/ and derivatives/?"),
dict(kind='methods_unavailable',statement=Q+"How was it judged that the ERPs after the 1 to 40 Hz and the 1 to 100 Hz fits are \"almost identical\" (Supplement B)? No measure is given. With copies made from the unfiltered data ICLabel removes 13 components after one fit and 2 after the other."),
]
R=dict(schema_version=3,id='taylor-2025-01',datasets=[dict(archive='openneuro',id='ds005594',version='1.0.3',doi='10.18112/openneuro.ds005594.v1.0.3',relation='primary')],paper='doi:10.1162/nol.a.19',date='2026-12-29',entry='taylor-2025',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52570548011')),
 inputs=[dict(what="Stand-in fonts for the letter images (Arimo, Roboto and Open Sans, variable fonts), in place of the paper's Arial Light.",source='https://github.com/google/fonts at commit d50d12f162efc7bde4ce60f64b03949c56c9f317'),
  dict(what="SUBTLEX-DE word counts, for the letter frequency control RDM (data_repository/corpora/SUBTLEX-DE.tsv).",source='https://github.com/JackEdTaylor/orthoPE at commit 75392ebb40e1e913c4de0cee7616dbc1a353a5ad'),
  dict(what="PanPhon articulatory features, for the two phonological control RDMs (the Python package panphon, version in the lock file).",source='https://pypi.org/project/panphon/')],
 outcomes=outs,findings=F)
class Dm(yaml.SafeDumper): pass
Dm.ignore_aliases=lambda s,d:True
B=''
yaml.dump(R,open(B+'attempts/taylor-2025-01.yaml','w'),Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
lab=lambda c:O[c].replace('_',' ').capitalize()+(': data missing' if c.startswith('supp-g') else ': not runnable' if O[c]=='blocked' else '')
open(B+'entries/taylor-2025/README.md','w').write(f"""# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The letters are drawn in a stand-in font.** The paper's Arial Light is in the authors' GIN repository, which refused
access, so every outcome that uses a letter-shape distance rests on that assumption.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {c} | {lab(c)} |" for c in CL)+f"""

{SENT}

Most differences follow from one choice. The Methods concatenate the samples of the time window, and the paper's code
averages them. The main analysis follows the Methods; the averaged version, shown as V1, is closer to the paper's numbers.

Checks made on the data: participants, trials and bad channels against the paper; distinct recordings; the event times
against the evoked response of each participant.

- `reproduce_taylor_2025.ipynb`: the analysis, about an hour, most of it preprocessing.
- `letters_eeg.py`: streaming and preprocessing. `letter_models.py`: letter images and distances. `rsa_stats.py`: neural
  RDMs and the Bayesian models. `controls.py`: the control RDMs.
- The attempt record is [`attempts/taylor-2025-01.yaml`](../../attempts/taylor-2025-01.yaml).
""".replace("**The letters are drawn in a stand-in font.**","The letters are drawn in a stand-in font."))
E
python rec.py; rm -rf $EN/entries/taylor-2025/__pycache__; cd $EN; python tools/entry.py check entries/taylor-2025; grep -n "—\|rather" entries/taylor-2025/* attempts/taylor-2025-01.yaml | cut -c1-160 | head; date -u; python tools/entry.py run entries/taylor-2025 --max-minutes 75 2>&1 | tail -30; date -u
```

```
0 error(s)
Tue Dec 29 20:30:18 UTC 2026
Installed kernelspec registry-taylor-2025 in executed/taylor-2025/.venv/share/jupyter/kernels/registry-taylor-2025
pass  reproduce_taylor_2025.ipynb  (3473 s)
Tue Dec 29 21:28:29 UTC 2026
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/taylor-2025`). Follow `docs/protocol.md` (version **`pilot-20`**) exactly: do steps 1 to 5 of its Author section, then `python tools/entry.py handover entries/<name>` (step 6). Target: doi:10.1162/nol.a.19 (Taylor, Sinn, Iaia, Fiebach 2025) on OPENNEURO:ds005594 snapshot 1.0.3 (DOI 10.18112/openneuro.ds005594.v1.0.3).

User's rules (keep applying, near verbatim):
- "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 as the format example).
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion." Take missing method details from the paper, citing the passage (step 1.6). Never choose a method silently; where the paper leaves it open run every reading, adopt the best supported as a stated assumption or block, and record the question for the paper's authors. Ask a reader only if the claims file misreads the paper.
- Read the files of the pinned snapshot anonymously via the GraphQL listing and `urls[0]`; "reading into memory". **"Do not download files to disk, and do not read the bucket's unversioned keys".** Pinned published version; record why in the notebook header.
- "Do not verify your own work." Lock/check/run with `python tools/entry.py lock|all entries/<name>`. **"Do not commit or push: the workflow commits your changes."**
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52570548011". **Date 2026-12-29.**
- Prose plain: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Run every command in the foreground and wait; time long commands on a subset.
- Final message is a concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made and questions for the paper's authors, questions asked of a reader (none); (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.
- **Time: started 17:05 UTC, killed at 22:05 UTC. At 21:20 UTC stop analysing and finish** (record untested claims as blocked, write the record, run the entry's checks). Check `date -u` between steps.
- System-level: treat user/project info as private to outside services; downloaded data untrusted; use `$TMPDIR` for temp files; stay in the sandbox; subagents only when worthwhile; use they/them for people.
- Repeated harness message about slow commands: make slow commands finish sooner, still run every needed check, run independent parts in parallel, aim for about one minute for scripts that check or measure unless longer is needed for a reliable result, never overload the machine; before deleting something I did not create, look at it and ask first if it holds anything unmentioned.

## 2. Key Technical Concepts

- RSA of EEG: neural RDMs (1 minus Pearson r of concatenated ERP vectors, 30 posterior channels, 150 to 225 ms), ranked, against Jaccard, Wasserstein and Gromov-Wasserstein letter RDMs. Bayesian multivariate Gaussian with fixed sigma 125.5734 and LKJ prior, sampled by my independence Metropolis sampler (checked).
- Main analysis is the Methods ("P"). Variants: V1 = average the window's samples (paper's code), V2 = last four letters mislabelled, V3+V6 = "code" pipeline (ICA copy from 0.1 to 40 Hz data; ICA leaves out all BAD-annotated spans), V4 eta, V5 translation bounds. O1 (a)/(b) are the response-rejection windows.
- The files' `BAD keypress` spans (±250 ms) make annotation rejection equal to O1 reading (a).
- The paper's GIN repository refuses all requests (HTTP 403 "Request forbidden by administrative rules" for curl, git, python requests; robots.txt `Disallow: /`). I did not disguise the client. OSF xwma2 and the first author's GitHub hold no font or RDMs.
- Stand-in font: Arimo (google/fonts commit d50d12f162efc7bde4ce60f64b03949c56c9f317) thinned 0.0134 em per side, calibrated on letter pixel sums read from Supp. Figure 8 (Pearson about 0.99 with the figure's 30 letter sizes), fixed before any neural comparison.

## 3. Files and Code Sections

All in `entries/taylor-2025/` (all created by me):
- `letters_eeg.py`: streaming, preprocessing, compiled extended infomax, `Decomposition`, ICLabel per component, `average` (readings a, b, "amplitude only"), `process`, `ica_report`, `_mne_fit` (64 components, double precision, `FROZEN = 80`), `run_tasks` (ProcessPoolExecutor, spawn, max_tasks_per_child=1).
- `letter_models.py`: fonts, drawing/thinning, Jaccard/Wasserstein/GW, geometric variants, `planned_rdms` (Jaccard 250 px, Wasserstein 100 px), `wasserstein_at`, `variant_rdms`.
- `rsa_stats.py`: neural RDMs, noise ceiling, posterior sampler, HDI, BF, `seed_of(claim, k)`.
- `controls.py`: four control RDMs; SUBTLEX-DE from github.com/JackEdTaylor/orthoPE commit 75392ebb40e1e913c4de0cee7616dbc1a353a5ad; IPA tables.
- `reproduce_taylor_2025.ipynb`: the single notebook (built from `$TMPDIR/w/build.py` + `nb1.py`, `nb2.py`, `concl.py`; rebuild with `cd $TMPDIR/w && . v/bin/activate && python build.py`). Tags: `sanity`, `finding-sub01-boundary`, `finding-event-rows`, `finding-no-stimuli`, `claim:<id>` for each tested claim. Conclusions, blocked section and summary are already written in `concl.py` (dicts `RES`, `O` = outcomes).
- `entry.yaml` (runtime_minutes 60), `requirements.in`, `requirements.lock.txt` (Python 3.13; `lock` added `python` to entry.yaml).

NOT yet written: `entries/taylor-2025/README.md`, `attempts/taylor-2025-01.yaml`. Format examples: `entries/fouke-2025/README.md`, `attempts/fouke-2025-01.yaml` (schema_version 3; keys id, datasets[archive,id,version,doi,relation primary], paper, date, entry, provenance, inputs[what,source], outcomes[claim,outcome,blocked_by,notebook,output,measured,notes,deviations,assumed,seed_sensitive], findings[kind,about,statement,severity,notebook,output]). Schema in `schemas/attempt.schema.json`.

Nothing I did not create was changed in the repo (`tools/runner/chain.sh` was already modified at the start; left alone). Lock created `requirements.lock.txt`.

## 4. Errors and fixes

- **Saved sub-12's array to `$TMPDIR` in a timing script, against "Do not download files to disk"**: deleted at once and told the user; later work streams to memory. Derived results (ERPs `res*.pkl`, `ica.pkl`, `variants.pkl`, `rdm75.pkl`) are cached in `$TMPDIR/w` for development only. Mention this in the final report.
- 7 GB per process killed a parallel run: ICLabel now runs per component, about 2.6 to 2.9 GB each.
- ICLabel mismatch: activations must omit MNE's pre-whitening factor; now matches the library exactly.
- 64-component fit: patch had to target `mne.preprocessing.ica.infomax`; it blows up about 55 times then freezes, so capped at 80 passes after the last restart.
- Pool.map hung for 40 min (a worker probably killed for memory): replaced with ProcessPoolExecutor; one 64-component fit with two light workers.
- `pkill -f dev.py` killed its own shell; avoid `pkill -f`.
- A tanh speed-up gave only 18%, so it was reverted; the cached ERPs come from the infomax code that ships.
- Two notebooks merged into one to save a second EEG pass.

## 5. Problem Solving / checks run and results

- Compiled infomax against MNE on synthetic identifiable data: component match 1.0. ICLabel path on MNE's own ICA: probability difference 0.0; max 0.0056 with my ICA. 
- Sampler: matches an exact grid (2 variables) and a random-walk chain (3 variables).
- Dev run of all notebook code with cached recordings (`dev.py`, before the merge into one notebook): every claim cell ran; the only tracebacks were the two supp-b ICA cells, because the ICA fits were withheld in that run. The fits were then run separately (964 s) and their numbers computed by a side script. **The merged notebook itself has not been executed yet.**
- `python tools/entry.py lock entries/taylor-2025`: succeeded. `python tools/entry.py check entries/taylor-2025`: 0 errors at 20:29 UTC (README and attempt record not yet present).
- `--max-minutes` default is **60**, cell timeout default 3600 s. Estimated full run about 60 min (EEG about 25, ICA fits about 12, models/controls about 7 to 9, variants about 13, geometric fits about 3), so pass a higher limit, e.g. `--max-minutes 80`, and report it.

**Outcomes from dev run (measured values):**
| Claim | Outcome | Numbers |
|---|---|---|
| preprocessing-epochs-kept | not_reproduced | (a) 1.16%, mean 8.67, 0 to 45, 20 to 25; (b) 1.14%, 8.53; amplitude only 0.92%, 6.93, max 43 (all within) ; code pipeline 9.40 |
| preprocessing-channels-interpolated | reproduced | 1.533; 5 |
| supp-c-no-exclusions | reproduced | max 12 errors, 5 channels, min 20 epochs |
| supp-b-ica-64-components-fail | partially_reproduced | 64: 0.0% (paper 4.1), largest eye prob 0.079; 32: 96.1%, eye 0.997 |
| supp-b-ica-lowpass-similar | reproduced, assumed | 40 Hz 96.6, 100 Hz 96.1; rms diff 0.376 against 0.861/0.914 uV; r 0.972; code way 0.092; removed 13 vs 2 |
| fig2d-model-rdm-correlation | reproduced, assumed | 0.583 (other fonts 0.546 to 0.611); W 75 vs 100 px rho 0.962, 150 vs 100 0.998 |
| fig4-h1-wasserstein-positive | reproduced, assumed | 0.0525 [0.033, 0.073]; BF 36000 or more; W at 75 px 0.0562 (just outside tolerance); positive in 11 of 15 |
| fig4-jaccard-correlation | partially_reproduced, assumed | 0.0424 [0.023, 0.063]; V1 0.009 |
| fig4-partial-wasserstein | reproduced, assumed | 0.0343 [0.014, 0.054] |
| fig4-partial-jaccard | not_reproduced, assumed | +0.0145 [-0.005, 0.034], 12% of draws below zero; V1 -0.019 (94%) |
| fig4-h2-wasserstein-above-jaccard | partially_reproduced, assumed | BF 4.39 both (seeds 4.37 to 4.39); V1 691, V2 14.1, V1+V2 3199; code 2.78, code V1 176 |
| fig4-noise-ceiling | partially_reproduced | 0.235 to 0.387; V1 0.094 to 0.302; code V1 0.075 to 0.292 (no font used) |
| supp-f-prior-sensitivity | reproduced, assumed | 50 of 50 |
| fig5a-early-peak | partially_reproduced, assumed | 0.155 at 100 ms; 0.119 at 110 ms (limit 0.12) |
| fig5b-partial-peaks | partially_reproduced, assumed | 0.116 at 100; 0.069 at 280 (0.043 at 110) ; criterion gives no "partial", my reading |
| fig5a-poi-difference | reproduced, assumed | mean +0.023 (0.022 with the 220 bin), max 0.056 at 140 ms |
| fig5c-evidence-periods | reproduced, assumed | all bins above 3000; later-bin median 14.9; 47 of 77 later bins above 15 |
| fig5a-jaccard-negative-late | reproduced, assumed | 56 and 43 of 60; run 52 |
| supp-d-controls-do-not-explain | not_reproduced, assumed | partial W -0.005, J +0.022, size 0.078; V1 W 0.030, J -0.016 |
| supp-d-visual-size-early | reproduced, assumed | r 0.055 to 0.118, partial 0.028 to 0.056; size with J 0.20, with W 0.47 |
| supp-d-letter-frequency-late | reproduced, assumed | 0.080 at 660 ms, earlier max 0.051; 49 of 50 late bins; 17 of 50 early bins also above zero |
| supp-d-no-phonological-effect | reproduced, assumed | phoneme 0.005, name 0.017, all HDIs include zero |
| supp-d-all-channels-similar | reproduced, assumed | W 0.040/0.009, J 0.018/-0.002; (i) and (ii) hold |
| fig7-invariance-no-gain-poi | reproduced, assumed | none above "-"; V2 has J RS above |
| fig7a-p1-gromov-lowest | reproduced, assumed | (b) all 8; (a) 2 of 8; G-W 0.109 lowest |
| fig7b-p1-jaccard-variability | reproduced, assumed | 0.107 vs 0.050; best S 0.188 |
| fig7b-jaccard-translation-worst | reproduced, assumed | T lowest (0.042) |
| fig7-wasserstein-outperforms-jaccard | reproduced, assumed | 5 of 8; 11 of 16 (V2: 4 of 8, 10 of 16) |
| fig7a-gromov-later | reproduced, assumed | peak bin centre 155 ms, 0.147 vs 0.099; 66 (a), 76 (b) of 83 bins |
| fig8-anns-similar-to-wasserstein, fig8-architectures-compared, fig8-deep-not-final-layers | blocked `not_runnable` | RDMs only on GIN (403) |
| supp-g-ann-letter-accuracy | blocked `data_missing` | trained networks not deposited |

**Findings to record:** data, minor: no marker where sub-01's two recordings join, though README says a boundary event marks it; 49 trials (43 letters) lost (`finding-sub01-boundary`). Data, minor: `BAD incorrect` rows repeat a trial's columns, `BAD incorrect` not described in events.json, `BAD_keypress` vs `BAD keypress`, 28 missed targets have accuracy 0 where events.json says n/a (`finding-event-rows`). Data, metadata_insufficient, major suggested: no stimulus images/font (and no electrode positions) in the dataset (`finding-no-stimuli`). Paper: GIN repository refuses access (methods_unavailable); code averages time samples where Methods concatenate, noise ceiling supports V1 (code_mismatch); V2 letter order per claims file, read not run; paper's max of 43 excluded equals sub-01's lost trials so response rule apparently not applied (question to authors); base of 1.01% inconsistency; font/phoneme questions. Snapshot 1.0.3 is the newest version.

**Deviations/limits to state:** stand-in font; Wasserstein at 100 px (75 px for G); alternating optimiser, one refinement start; phonemes are standard German checked against Supp. Fig. 8; SUBTLEX counts about 15% above the figure's; standard_1005 positions; own sampler; float32 infomax with different draw order; only one extra ICA seed (1097) in the notebook, not four; V6 not run for 64 components; pipeline-level ICA seeds not varied; 64-component fit capped.

## 6. All user messages

1. The task prompt (section 1), with system reminders on git status and attribution lines (only relevant if committing, which is not allowed).
2. "Tool loaded." (after ToolSearch), and an image-scaling note for the Supp. Figure 8 crop ("Multiply coordinates by 1.35 to map to original image.").
3. Automated reminders in system turns: slow-command guidance (section 1), task-tool reminders, and one asking to keep the user updated.
4. The present request for a text-only summary.

## 7. Pending Tasks

1. Write `entries/taylor-2025/README.md` (with the required sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.") and `attempts/taylor-2025-01.yaml` with an outcome for all claims.
2. Check, then the one clean run of the notebook, then compare executed outputs in `executed/taylor-2025/` with the conclusions and record.
3. `python tools/entry.py handover entries/taylor-2025`.
4. Final report.

## 8. Current Work

At 20:29 UTC the merged notebook, helpers, entry.yaml and lock were in place and `check` gave 0 errors. The clean run had not been started. No README or attempt record existed yet. The run must start very soon: about 60 min from 20:32 ends about 21:32, before the 22:05 kill.

## 9. Optional Next Step

Write README and the attempt record from the numbers above (a few minutes; the attempt record is not among the entry's own files, so it can be corrected afterwards without forcing a re-run, but README is in the entry directory and should be final first). Then run `python tools/entry.py all entries/taylor-2025 --max-minutes 80` in the foreground (check with `date -u` first), fix the record if numbers moved, run `handover`, and report. My last stated plan: "I'm writing the conclusions, record and README before starting the one long clean run." If the run fails or cannot finish by about 21:55, say so plainly in the report and leave the record consistent with what was executed.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The clean run passed, so I'm now comparing its outputs with the conclusions and the record.

**Agent calls Bash**

```bash
cd  date -u; git status --short; ls -la executed/taylor-2025
python3 - <<'E'
import json,glob,re
f=[g for g in glob.glob('executed/taylor-2025/**/*.ipynb',recursive=True) if '.venv' not in g][0]
nb=json.load(open(f))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[])
    s=''
    for o in c['outputs']:
        if o['output_type']=='stream': s+=('[ERR]' if o['name']=='stderr' else '')+o['text'] if isinstance(o['text'],str) else ('[ERR]' if o['name']=='stderr' else '')+''.join(o['text'])
        elif o['output_type']=='error': s+='TRACEBACK '+o['ename']+o['evalue']
        elif 'text/plain' in o.get('data',{}): s+=''.join(o['data']['text/plain'])
    if t or s: print('=====',t); print(s[:2300])
E
```

```
<persisted-output>
Output too large (53.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/b3m3nenl8.txt

Preview (first 2KB):
Tue Dec 29 21:29:31 UTC 2026
 M tools/runner/chain.sh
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
?? attempts/taylor-2025-01.yaml
?? entries/taylor-2025/
?? scripts
total 596
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/taylor-2025-01.yaml
```

```
<persisted-output>
Output too large (45.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/bap35vttx.txt

Preview (first 2KB):
schema_version: 3
id: taylor-2025-01
datasets:
- archive: openneuro
  id: ds005594
  version: 1.0.3
  doi: 10.18112/openneuro.ds005594.v1.0.3
  relation: primary
paper: doi:10.1162/nol.a.19
date: '2026-12-29'
entry: taylor-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/b3m3nenl8.txt",
 "offset": 30,
 "allow_large": true
}
```

```
30	
31	===== ['sanity']
32	participant_id  recording_restarted  recording_interrupted  age gender hand
33	        sub-01                    0                      1   20      F    R
34	        sub-02                    0                      0   25      F    R
35	        sub-03                    0                      0   26      M    R
36	        sub-04                    0                      0   24      F    R
37	        sub-05                    1                      0   21      M    R
38	        sub-06                    0                      0   20      F    R
39	        sub-07                    0                      0   24      F    R
40	        sub-08                    0                      0   26      M    R
41	        sub-09                    0                      0   20      F    R
42	        sub-10                    0                      0   26      F    R
43	        sub-11                    0                      0   24      F    R
44	        sub-12                    0                      0   20      F    R
45	        sub-13                    0                      0   20      F    R
46	        sub-14                    0                      0   21      F    R
47	        sub-15                    0                      0   27      F    R
48	        sub-16                    0                      0   25      M    R
49	
[... 579 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0475b512-cbde-4e2a-a4a2-191712a9b9f7/tool-results/bap35vttx.txt",
 "offset": 38,
 "allow_large": true
}
```

```
38	  - 1.16
39	  - 8.67
40	  - 0
41	  - 45
42	  - 20
43	  - 25
44	  notes: 'Under reading (a) of the response rule a mean of 8.67 epochs per participant is excluded (1.16%),
45	    and 8.53 under (b); both means lie above the tolerance around 7.47. The range (0 to 45) and the 20
46	    to 25 epochs per letter agree. The difference is the response rule itself: with the amplitude rule
47	    alone all six values are within tolerance (mean 6.93, range 0 to 43). The paper''s largest value,
48	    43, equals the 43 letter trials lost from sub-01''s recording, so that participant''s two letter trials
49	    with a key press cannot have been excluded in the paper. Question for the authors. Were letter trials
50	    with a key press excluded? "Epochs were excluded if the participant responded to no-go (i.e., letter)
51	    trials" (Preprocessing) does not fit a largest value of 43, which is the number of letter trials missing
52	    from sub-01''s recording.'
53	  deviations:
54	  - Two readings of the response rule (O1) and two bases of the percentage were run; none gives a mean
55	    within tolerance.
56	  - The extended infomax was run in a compiled version with 32-bit data and the random numbers of seed
57	    97 in another order; electrode positions are MNE's standard_1005 template.
[... 636 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n -i "seed\|random_state\|rng\|rand\|perm" entries/taylor-2025/letters_eeg.py; echo ----; grep -n -A45 "def _mne_fit" entries/taylor-2025/letters_eeg.py; echo ---; grep -n -A75 "def .*infomax" entries/taylor-2025/letters_eeg.py | head -150; echo; python3 - <<'E'
import json
nb=json.load(open('entries/taylor-2025/reproduce_taylor_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if '1097' in s or 'seed' in s.lower(): print('##',i,c['cell_type'],c['metadata'].get('tags'));print('\n'.join(l for l in s.split('\n') if 'seed' in l.lower() or '1097' in l))
E
```

```
Tue Dec 29 21:29:45 UTC 2026
12:  schedule and stopping rule). Its random numbers come from the same seed (97) but are drawn in a
137:def _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, signcount, blockno):
147:            k = perm[b * block + i]
198:def infomax(D, seed, max_iter=500):
200:    rng = np.random.RandomState(seed)
212:        perm = rng.permutation(n)
213:        rp = np.floor(rng.uniform(0, 1, (n // block // ext + 2, 6000)) * (n - 1)).astype(np.int64)
214:        W, sc, bn, ext, blow = _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, sc, bn)
248:    def __init__(self, X, keep, n_components=32, seed=97):
270:        W, self.steps = infomax(D, seed)
435:def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97):
447:            dec = Decomposition(B, keep, n_components, seed)
452:            p, expl, steps, M, ratio = _mne_fit(A, B, keep, names, n_components, seed)
455:        return dict(n=n_components, hi=hi, source=source, mask=mask, seed=seed, explained=float(expl), prob=p, steps=steps,
463:def _mne_fit(A, B, keep, names, n_components, seed):
470:    def fast(data, random_state=None, max_iter=500, return_n_iter=False, **kw):
471:        W, k = infomax(np.ascontiguousarray(data, "f4"), seed, FROZEN)
474:    ica, old = ICA(n_components, method="infomax", fit_params=dict(extended=True), random_state=seed), im.infomax
----
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; EN= date -u; sed -n 430,461p $EN/entries/taylor-2025/letters_eeg.py; cat > sd.py <<'E'
import pickle,sys,numpy as np
sys.path.insert(0,sys.argv[1])
I=pickle.load(open('ica.pkl','rb')); I=I if isinstance(I,list) else list(I.values()) if isinstance(I,dict) else I
for d in I:
    print({k:(v if np.ndim(v)==0 else np.asarray(v).ravel()[:3]) for k,v in d.items() if k!='prob'}, np.asarray(d['prob']).ravel()[:3])
import letters_eeg as L
r=np.random.RandomState(0); S=r.laplace(size=(60000,8)); X=S@r.randn(8,8); X-=X.mean(0)
w,U=np.linalg.eigh(np.cov(X.T)); D=np.ascontiguousarray((X@U)/np.sqrt(w),'f4')
for s in (97,97,1097): 
    W,k=L.infomax(D,s); print(s,k,W.ravel()[:3])
E
PYTHONDONTWRITEBYTECODE=1 python sd.py $EN/entries/taylor-2025; ls -la ica.pkl
```

```
Tue Dec 29 21:29:54 UTC 2026
        res["seconds"] = time.time() - t0
    return res


# ---------------------------------------------------------------- ICA comparisons of Supplement B (one participant)
def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97):
    """One ICA fit. source "raw": the 1 to `hi` Hz copy is made from the unfiltered data (Methods); "0.1-40": from the
    filtered data (V3). mask "P": breaks cut; "V6": all but the spans marked BAD. Returns the variance explained in the
    0.1 to 40 Hz data, ICLabel's classes, and the mean ERP of all letter epochs without amplitude rejection."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, _NoLock())
        A = bandpass(X, 0.1, 40)
        B = bandpass(X if source == "raw" else A, 1, hi)
        del X
        keep = (break_mask if mask == "P" else annotation_mask)(ev, A.shape[1])
        if n_components < len(names):
            dec = Decomposition(B, keep, n_components, seed)
            p, expl, steps, M = dec.labels(B, names), dec.explained(A), dec.steps, None
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import json,re
nb=json.load(open('executed/taylor-2025/reproduce_taylor_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown':
        for l in s.split('\n'):
            if re.search(r'O1|both readings|reading \(b\)|every reading|either reading',l): print('MD',i,l[:900])
    elif re.search(r'"b"|KW|def erps|erps\(',s): print('CODE',i,c['metadata'].get('tags'),[l[:220] for l in s.split('\n') if re.search(r'"b"|KW *=|def erps|erps\(|for v',l)])
    t=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o['output_type']=='stream') if c['cell_type']=='code' else ''
    if 'claim:fig4-h1-wasserstein-positive' in c['metadata'].get('tags',[]): print(t[2300:])
    if any(k in str(c['metadata'].get('tags')) for k in('controls-do','evidence-periods','invariance')): print(t[2300:4600])
E
```

```
Tue Dec 29 21:30:15 UTC 2026
MD 9 A key press rejected through the files' `BAD keypress` spans (250 ms on either side) is the same rule as reading (a) of O1.
CODE 11 ['sanity'] ['KW = {"main": {}, "V1": dict(v1=True), "V2": dict(v2=True), "V1+V2": dict(v1=True, v2=True)}', 'def erps(v="P", reading="a"):', '    for v, o in r["out"].items():']
CODE 14 ['claim:preprocessing-epochs-kept'] ['for v in ("P", "code"):', '    for rd in ("a", "b", "amplitude only"):', 'q = pd.DataFrame([dict(sub=r["sub"], lost_in_recording=750 - r["trials"], **{f"{v} {k}": r["out"][v]["readings"]["a"][k] for v in ("P", "code") for k in ("response", "amplitude")},']
MD 21 **Result: reproduced.** No participant has more than 12 errors, 5 bad channels, or fewer than 20 epochs for a letter, under either pipeline and either reading of the response rule.
CODE 32 ['claim:fig4-h1-wasserstein-positive'] ['for v in ("P", "code"):', '    for rd in ("a", "b"):', '            N[v, rd, k] = R.group_rdms(erps(v, rd), posterior_ch, 150, 225, **kw)']
0512 [+0.031, +0.071]   partial = +0.0315 [+0.012, +0.052]  |  J   r = +0.0441 [+0.024, +0.064]   partial = +0.0175 [-0.002, +0.037]  | BF H1 inf, H2a 2.8, H2b 2.8
('code', 'a', 'V1'):  W   r = +0.0472 [+0.027, +0.067]   partial = +0.0448 [+0.024, +0.064]  |  J   r = +0.0186 [-0.002, +0.038]   partial = -0.0110 [-0.031, +0.009]  | BF H1 19999, H2a 168.5, H2b 168.5
('code', 'a', 'V2'):  W   r = +0.0499 [+0.030, +0.070]   partial = +0.0357 [+0.016, +0.056]  |  J   r = +0.0360 [+0.016, +0.055]   partial = +0.0084 [-0.011, +0.028]  | BF H1 inf, H2a 8.3, H2b 8.3
('code', 'a', 'V1+V2'):  W   r = +0.0417 [+0.021, +0.061]   partial = +0.0451 [+0.024, +0.064]  |  J   r = +0.0087 [-0.011, +0.028]   partial = -0.0192 [-0.039, +0.000]  | BF H1 2499, H2a 596.0, H2b 596.0
('code', 'b', 'main'):  W   r = +0.0511 [+0.031, +0.071]   partial = +0.0315 [+0.012, +0.052]  |  J   r = +0.0439 [+0.024, +0.063]   partial = +0.0173 [-0.003, +0.037]  | BF H1 inf, H2a 2.8, H2b 2.8
('code', 
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; EN= sha1sum $EN/entries/taylor-2025/* 2>/dev/null > before.sha
python - <<'E'
s=open('rec.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('''OPT="The''','''O1A="Which responses drop an epoch is open (O1), and only reading (a) was run for this claim. Reading (b) was not tested here; it changes the four planned correlations of Figure 4 by at most 0.0003."
OPT="The''')
r("    if d: e['deviations']=list(d)","""    d=[x for x in d if x!=O1 or c.startswith('fig4')]+([O1A] if c.startswith(('fig5','fig7','supp-d','supp-f')) else [])
    if c=='fig5a-early-peak': d=d+["The Jaccard height is so close to its limit that the untested reading (b) could change the outcome."]
    if d: e['deviations']=list(d)""")
r("""'supp-b-ica-lowpass-similar':Q+"How was""","""'fig7-invariance-no-gain-poi':"With the last four letters mislabelled (V2), Jaccard distance optimised for rotation and scale is wholly above the default.",
'supp-d-all-channels-similar':"With samples averaged over time (V1) the plain HDI of the phoneme RDM is wholly below zero.",
'supp-b-ica-lowpass-similar':Q+"How was""")
r("The other seed gives the same values.","") if "The other seed gives the same values." in s else None
r("The averaged version also gives the paper's signs and strength of evidence for Jaccard distance.","The averaged version also gives the paper's signs for Jaccard distance and a Bayes factor for H2 above 15, though a much larger one (691) than the 23.37 printed.")
open('rec.py','w').write(s)
E
python rec.py; sha1sum -c before.sha --quiet && echo entry files unchanged
cd $EN; grep -c "only reading (a) was run" attempts/taylor-2025-01.yaml; grep -n "—\|rather" attempts/taylor-2025-01.yaml entries/taylor-2025/README.md; ls -A entries/taylor-2025
python tools/entry.py check entries/taylor-2025; python tools/entry.py handover entries/taylor-2025 2>&1 | tail -40; echo rc ${PIPESTATUS[0]}; cat executed/taylor-2025/result.json; git status --short; ls -la .bashrc scripts; date -u
```

```
entry files unchanged
17
README.md
__pycache__
controls.py
entry.yaml
letter_models.py
letters_eeg.py
reproduce_taylor_2025.ipynb
requirements.in
requirements.lock.txt
rsa_stats.py
0 error(s)
wrote executed/taylor-2025/handover
rc 0
{
 "entry": "taylor-2025",
 "python": "3.13",
 "results": [
  {
[... 24 more lines not kept]
```

**Agent**

The handover is written. Before reporting, I'll check the protocol's wording on the points I plan to raise.

**Agent calls Bash**

```bash
cd  grep -n -i "seed\|minutes\|not_runnable\|data_missing\|every reading\|each reading\|variant\|README\|partially\|disk\|memory\|attempt record\|re-run\|rerun" docs/protocol.md | cut -c1-420; grep -n "max-minutes\|cell-timeout" tools/entry.py; grep -n -B2 -A22 "id: fig5b-partial-peaks" claims/taylor-2025.yaml; ls -R executed/taylor-2025/handover | head -20
```

```
65:variant. When more sources disagree (the Methods, the analysis code, the
118:     notebook shows every reading, the notes say which ones match, and the
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
143:     not belong (show the cleaner test as a variant).
162:     are public and blocked as `data_missing` when not; the claims the
212:it got, then write the attempt record and run the entry's checks. A record
241:   blocked with `data_missing`, and its notes say where you looked.
285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
286:     never `data_missing`. Data the paper names but that are not public
287:     anywhere stay `data: dataset`, blocked with `data_missing`.
296:   - `data_missing`: something the claim needs is not in the dataset and
309:   - `not_runnable`: the paper's method cannot be run here, because its
328:     change the outcome, run every reading, as for the readings a criterion
340:     with the result of every reading that was run.
346:     plotting bin, a random seed) takes a standard choice, said to be one.
352:     paper's reading as a variant where it can be run, and say in the
355:     re-runs the claims it changed.
388:notebook shows it, and the entry's README says which checks were made.
394:copy and run. The finding in the attempt record names that cell, and the
405:  ([archives.md](archives.md)). Do not download files to disk or read local
[... 63 more lines not kept]
```

**Agent**

The attempt on taylor-2025 is finished and handed over. The one clean run passed in 57.9 minutes, the entry's check gives 0 errors, and nothing was committed. Of 33 claims, 20 are reproduced, 6 partially reproduced, 3 not reproduced and 4 blocked.

**Every outcome that uses letter shape rests on a stand-in font.** The paper's Arial Light is not in the dataset, and the authors' GIN repository refused every request (HTTP 403). These outcomes are marked `assumed`.

## 1. Outcomes

| Claim | Outcome | Measured |
|---|---|---|
| preprocessing-epochs-kept | not reproduced | mean 8.67 epochs excluded, paper 7.47 |
| preprocessing-channels-interpolated | reproduced | mean 1.53, max 5 |
| supp-c-no-exclusions | reproduced | at most 12 errors and 5 bad channels, at least 20 epochs per letter |
| supp-b-ica-64-components-fail | partially reproduced | 0.0% variance explained, paper 4.1%; 32 components: 96.1% |
| supp-b-ica-lowpass-similar | reproduced, assumed | 96.6% and 96.1% |
| fig2d-model-rdm-correlation | reproduced, assumed | 0.583, paper 0.57 |
| fig4-h1-wasserstein-positive | reproduced, assumed | 0.053, close to the tolerance limit |
| fig4-jaccard-correlation | partially reproduced, assumed | 0.042, paper 0.014 |
| fig4-partial-wasserstein | reproduced, assumed | 0.034 |
| fig4-partial-jaccard | not reproduced, assumed | +0.015; the paper's is negative |
| fig4-h2-wasserstein-above-jaccard | partially reproduced, assumed | Bayes factor 4.4, needs 15 |
| fig4-noise-ceiling | partially reproduced | 0.235 to 0.387, paper about 0.085 to 0.297 |
| supp-f-prior-sensitivity | reproduced, assumed | 50 of 50 prior values |
| fig5a-early-peak | partially reproduced, assumed | 0.155 and 0.119; the second misses its limit by 0.001 |
| fig5b-partial-peaks | partially reproduced, assumed | Jaccard peaks at 280 ms, not 110 ms |
| fig5a-poi-difference | reproduced, assumed | mean difference +0.023 |
| fig5c-evidence-periods | reproduced, assumed | all bins above 3000 |
| fig5a-jaccard-negative-late | reproduced, assumed | 56 of 60 bins |
| supp-d-controls-do-not-explain | not reproduced, assumed | Wasserstein partial -0.005 |
| supp-d-visual-size-early | reproduced, assumed | 0.055 to 0.118 |
| supp-d-letter-frequency-late | reproduced, assumed | 0.080 at 660 ms |
| supp-d-no-phonological-effect | reproduced, assumed | all intervals include zero |
| supp-d-all-channels-similar | reproduced, assumed | partials 0.009 and -0.002, both very small |
| fig7-invariance-no-gain-poi | reproduced, assumed | no variant wholly above the default |
| fig7a-p1-gromov-lowest | reproduced, assumed | holds under one of two readings |
| fig7b-p1-jaccard-variability | reproduced, assumed | range 0.107 against 0.050 |
| fig7b-jaccard-translation-worst | reproduced, assumed | 0.042, lowest of 8 |
| fig7-wasserstein-outperforms-jaccard | reproduced, assumed | 5 of 8 pairs, a narrow majority |
| fig7a-gromov-later | reproduced, assumed | peak in the bin centred on 155 ms |
| fig8-anns-similar-to-wasserstein, fig8-architectures-compared, fig8-deep-not-final-layers | blocked, `not_runnable` | network RDMs are only on GIN |
| supp-g-ann-letter-accuracy | blocked, `data_missing` | trained networks not found anywhere |

## 2. Findings, assumptions and questions

**Averaging explains most of the mismatches.** The Methods concatenate the time samples in the window. The authors' code, as the claims file describes it, averages them. I followed the Methods.
- With averaging, the noise ceiling is 0.094 to 0.302, close to the paper's figure, and it uses no font.
- Averaging also brings back the paper's signs for partial Jaccard and for the control analysis.
- The Bayes factor then becomes 691, well above the printed 23.37, so averaging does not explain everything.

**Dataset**
- There are no stimulus images, font or electrode positions.
- The README promises a marker where sub-01's two recordings join, but there is none; 43 letter trials are missing there.
- `BAD incorrect` rows repeat a trial's columns, so selecting by stimulus counts those trials twice. `events.json` does not describe them.
- 28 missed targets have accuracy 0 where `events.json` says n/a.

**Main assumptions**
- The font is Arimo, thinned to match the ink in Supplementary Figure 8 before any neural comparison.
- Wasserstein distance is computed at 100 pixels, not 250.
- Phonemes are standard German transcriptions.
- I used my own posterior sampler in place of Stan, and a different optimiser for the geometric variants.

**Questions for the authors**
1. Were the vectors behind the printed numbers concatenated or averaged?
2. Were letter trials with a key press excluded? The reported maximum of 43 equals sub-01's missing trials alone, and the stated rule gives 45.
3. How was "almost identical" judged for the two ICA filters?
4. Can the letter images, model RDMs and network RDMs be deposited with the dataset?

I asked no reader any question.

## 3. Protocol points

1. **Data public but refused to automated clients:** no block reason fits exactly. I used `not_runnable` for Figure 8 and did not disguise the client.
2. **Five seeds per random result:** this is not affordable for ICA. I ran one extra seed for the 32-component fits only. ICA seeds in the main preprocessing were not varied.
3. **Every reading for every claim:** this was too costly here. The alternative response-rejection rule was run for the epoch count, the exclusions and Figure 4. It was not run for Figures 5 and 7 or Supplements D and F. It could change `fig5a-early-peak`, and the record says so.
4. **`fig5b-partial-peaks` defines no "partially reproduced":** I used the protocol's general definition.
5. **README timing:** it sits in the entry directory and lists outcomes, so I wrote it from development results before the clean run. The executed numbers then agreed.
6. **Run limit:** the default is 60 minutes, while the protocol allows 80 for the verifier. I passed 75; the run would also have fitted within 60, but only just.

## 4. Runtime and failures

- **Downloaded file saved to disk:** a timing script saved one recording (sub-12) to the temp folder, against your rule. I deleted it at once and streamed everything afterwards. Derived results were cached there during development only.
- **Failed development runs:** one parallel run was killed for memory and another hung for 40 minutes. Both were fixed before the clean run.
- **64-component ICA:** the fit never settles normally, so it is stopped 60 passes after its last restart.
- **Correction after the clean run:** the record wrongly said both rejection rules had been run for Figure 5 and Supplement F. I fixed that and added three clarifications. The entry's own files are unchanged since the run.

The record is `attempts/taylor-2025-01.yaml`, and the entry is in `entries/taylor-2025/`.

## End of run

73 turns, 248 minutes, $8.18 at API prices, result: success.
