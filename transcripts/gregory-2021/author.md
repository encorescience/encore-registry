# gregory-2021 · author · run 52689851026

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts tools docs docs/archives; nproc; free -g
```

**Agent calls Bash**

```bash
cat claims/gregory-2021.yaml README.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (89.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/b7rnwajt4.txt

Preview (first 2KB):
Wed Dec 30 06:23:02 UTC 2026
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
Output too large (66.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/biv12icqz.txt

Preview (first 2KB):
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md | cut -c1-2000 | head -c 29000
```

**Agent calls Bash**

```bash
wc docs/protocol.md; tail -c +29001 docs/protocol.md | head -c 29000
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

```
819  8295 50016 docs/protocol.md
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
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 docs/protocol.md | head -c 29500; ls . paper entries claims attempts tools docs; nproc; free -g
```

**Agent calls Bash**

```bash
head -c 29500 claims/gregory-2021.yaml
```

```
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
# and read-me files were read, and it lists no EEG analysis script.
#
[... 468 more lines not kept]
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/bor5j5iwd.txt

Preview (first 2KB):
.:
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
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/gregory-2021.yaml | head -c 29500; wc -c claims/gregory-2021.yaml
```

```
on in alpha power
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E4 and E6, alpha, social
    against non-social cue, 2.5 to 3.5 s, all electrodes, with the readings for joining valid and
    invalid trials of fig4a-cue-shift-theta-lower-social. The paper prints no P. Reproduced when no
    cluster has P < 0.05 and the group mean alpha over all electrodes and the window is below 0 dB for
    both cues; partially reproduced when no cluster is found but alpha is not below baseline for both;
    not reproduced when a cluster has P < 0.05.
- id: eye-contact-no-difference
  statement: When the cue first moved to face the participant (1.5 to 2.5 s), neither alpha nor theta
    power differed between the social and non-social cues.
  source: Results, Cue shift window, last paragraph
  quote: we compared effects in alpha and theta between the social and non-social cue at the 1.5-s (shift
    up starts) to 2.5-s interval. Results show no significant differences in alpha or theta power
    changes between cue types in this interval
  criterion: A claim of absence, judged on the paper's test. Methods E1 to E4 and E6, alpha and theta
    separately, social against non-social cue, 1.5 to 2.5 s, all electrodes, with the readings for
    joining valid and invalid trials of fig4a-cue-shift-theta-lower-social. The paper prints no P.
    Reproduced when no cluster has P < 0.05 in either band; partially reproduced when that holds in one
    band only; not reproduced when both bands have one.
- id: fig4b-encoding-theta-social-lower-valid
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md | head -c 15000; ls -la paper; wc -c README.md docs/design.md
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
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '325,470p' docs/protocol.md
```

```
the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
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
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +26001 paper/*.txt | head -c 17500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025 papers | head -40; ls paper; cat papers/datasets/gregory-2021.yaml; cat attempts/fouke-2025-01.yaml | head -c 14000; ls questions summaries| head; ls transcripts | grep greg
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
10.1093-scan-nsab123.supp-scan-21-182-File002.docx
10.1093-scan-nsab123.txt
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml; ls -la; cat README.md; head -c 9000 *.py | head -230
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
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -c 15000 docs/design.md; python tools/entry.py --help; df -h . ; nproc; free -g
```

```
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
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import zipfile,re,sys
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);print(re.sub(r'<[^>]+>','',x)[:28000])
print([ (n.filename,n.file_size) for n in z.infolist() if 'media' in n.filename])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId:"ds003702", tag:"1.0.2"){ description{Name ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls} } }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'content-type':'application/json'})
d=json.load(urllib.request.urlopen(r))['data']['snapshot'];json.dump(d,open('files.json','w'))
print(d['description']);f=[x for x in d['files'] if not x.get('directory')];print(len(f),sum(x['size'] for x in f)/1e9)
import re,collections
for x in f:
  if 'sub-' not in x['filename'] or 'sub-01' in x['filename']: print(x['filename'],x['size'],x['id'][:20])
c=collections.Counter(re.sub(r'\d+','#',x['filename']) for x in f);print(c)
E
cd $TMPDIR; python3 ls.py; date -u; which uv; echo $TMPDIR
```

```
{'Name': 'Social Memory cuing', 'ReferencesAndLinks': ['Samantha E A Gregory, Hongfang Wang, Klaus Kessler, EEG Alpha and Theta Signatures of Socially and Non-Socially Cued Working Memory in Virtual Reality, Social Cognitive and Affective Neuroscience, 2021;, nsab123 https://academic.oup.com/scan/advance-article/doi/10.1093/scan/nsab123/6437613?searchresult=1', 'Gregory, S. E. A., Wang, H., & Kessler, K. (2022). A dataset of EEG recordings from 47 participants collected during a virtual reality working memory task where attention was cued by a social avatar and non-social stick cue. Data in Brief, 41, 107827. https://doi.org/10.1016/j.dib.2022.107827'], 'HowToAcknowledge': None}
502 65.421861135
CHANGES 188 f899d7e715752d93a4d4
README 4581 1d088e901bb1c1435311
dataset_description.json 1052 ac8c63f075a5a1633d7b
.gitattributes 284 cbe8be6ae0096250c16b
participants.json 369 a9cb89c7c500413b0d1e
participants.tsv 1327 bdb700382c1c82b48a56
sub-01/eeg/sub-01_task-SocialMemoryCuing_channels.tsv 695 cc0b0c7fca45a6cfb76e
sub-01/eeg/sub-01_task-SocialMemoryCuing_eeg.eeg 500435232 MD5E-s500435232--e89
sub-01/eeg/sub-01_task-SocialMemoryCuing_eeg.json 646 9ff2cafd87f0ca49a951
sub-01/eeg/sub-01_task-SocialMemoryCuing_eeg.vhdr 1833 MD5E-s1833--cdefbf8b
sub-01/eeg/sub-01_task-SocialMemoryCuing_eeg.vmrk 75210 MD5E-s75210--e1825fb
derivatives/ReadMeDerivatives.txt 888 MD5E-s888--9648e205a
derivatives/TrialInformationEEGProcessedData.txt 1970 MD5E-s1970--62123136
derivatives/EEGPreprocessedDataTableStudy/sub-01.zip 537579378 MD5E-s537579378--4e8
derivatives/EEGPreprocessedDataTableStudy/sub-01/ProcessedData/data_ica.mat 538746562 MD5E-s538746562--8e9
derivatives/BehaviouralData_TableStudyVR/Data_Dictionary_dataTablestudyBehaviouralVRCollated.txt 3267 MD5E-s3267--9a7f1dc4
derivatives/BehaviouralData_TableStudyVR/dataTablestudyBehaviouralVRCollated.csv 9889 MD5E-s9889--22da6029
derivatives/BehaviouralData_TableStudyVR/TableStudyRawdata/DataDictionarybehaviouralVRData.txt 2395 MD5E-s2395
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > cat.py <<'E'
import json,urllib.request,sys
d=json.load(open('files.json'))
U={x['filename']:x for x in d['files']}
for p in sys.argv[1:]:
  for k in U:
    if p in k and not U[k].get('directory'):
      print('=====',k); print(urllib.request.urlopen(U[k]['urls'][0]).read().decode('utf8','replace'))
E
python3 cat.py code/Analysis
```

```
===== code/Analysis_MatlabScript_Fieldtrip.txt
%% This script puts the data into conditions, performs a decibel baseline and analysises the data
%This is run on data once it has been fully preprocessed including the ICA data cleaning. So on the rocessed derived data, not the raw data
clear variables
restoredefaultpath
addpath [path to Fieldtrip]; %Example path
ft_defaults;
%%
% Frequency analysis
%T=0 is when the cue appears
%trialinfo(:,16) holds the accuracy for the 1st q
%trialinfo(:,17) holds the accuracy for the 2nd q

%%

load layout_64WG.mat
 cfg = [];
  cfg.layout = layout_64WG;
  layout = ft_prepare_layout(cfg);
  
[... 755 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 cat.py code/Cleaning code/Prepro code/ReadMe code/TrialInfo README ReadMeDer Notes.txt _Note.txt participants.tsv CHANGES
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 cat.py dataset_description participants.json Data_Dictionary DataDictionary README_Beh dataTablestudyBehaviouralVRCollated.csv | cut -c1-900 | head -150; python3 cat.py sub-01_task-SocialMemoryCuing_participant sub-01_task-SocialMemoryCuing_eeg.json sub-01_task-SocialMemoryCuing_eeg.vhdr| head -120
```

```
===== code/CleaningandRe-referencing_MatlabScript_Fieldtrip.txt
% This script shows the methods used to interpolate, rereference and perform ICA 


%% Channel interpolation
cfg = [];
cfg.neighbours     = neighbours;
cfg.elec = ft_read_sens('standard_1005.elc');
cfg.missingchannel = [];
cfg.badchannel     = {'C3','P1'}';
cfg.method         = 'average';
data_fixed = ft_channelrepair(cfg,data_eeg);



%%Rereferenece interpolated
cfg            = [];
cfg.channel    = 'all';

cfg.reref      = 'yes';
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import zipfile,re,sys
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);print(re.sub(r'<[^>]+>','',x)[:28000])
print([ (n.filename,n.file_size) for n in z.infolist() if 'media' in n.filename])"; head -c 15000 docs/design.md; python tools/entry.py --help; cat README.md | head -c 10000
```

```
===== dataset_description.json
{
    "Name": "Social Memory cuing",
    "ReferencesAndLinks": [
        "Samantha E A Gregory, Hongfang Wang, Klaus Kessler, EEG Alpha and Theta Signatures of Socially and Non-Socially Cued Working Memory in Virtual Reality, Social Cognitive and Affective Neuroscience, 2021;, nsab123 https://academic.oup.com/scan/advance-article/doi/10.1093/scan/nsab123/6437613?searchresult=1",
        "Gregory, S. E. A., Wang, H., & Kessler, K. (2022). A dataset of EEG recordings from 47 participants collected during a virtual reality working memory task where attention was cued by a social avatar and non-social stick cue. Data in Brief, 41, 107827. https://doi.org/10.1016/j.dib.2022.107827"
    ],
    "Authors": [
        "Samantha Gregory",
        "Hongfang Wang",
        "Klaus Kessler"
    ],
    "BIDSVersion": "1.6.0",
    "License": "CC0",
    "Funding": [
        "This work was supported by a Leverhulme Trust early career fellowship [ECF-2018-130] awarded to S.E.A. Gregory.)."
    ],
    "DatasetDOI": "doi:10.18112/openneuro.ds003702.v1.0.2"
}
===== participants.json
[... 251 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > peek.py <<'E'
import json,urllib.request,time,resource
d=json.load(open('files.json'));U={x['filename']:x for x in d['files']}
k='derivatives/EEGPreprocessedDataTableStudy/sub-01/ProcessedData/data_ica.mat'
t=time.time();b=urllib.request.urlopen(U[k]['urls'][0]).read();print(U[k]['urls'][0],len(b),time.time()-t,b[:120])
E
python3 peek.py; python3 -c "import scipy,h5py,numpy;print(scipy.__version__)"
python3 - <<'E'
import json;d=json.load(open('files.json'))
for x in d['files']:
  if 'data_ica' in x['filename']: print(x['filename'].split('/')[2],x['size']/1e6,x['id'][:40])
E
for f in ft_freqanalysis.m specest/ft_specest_wavelet.m ft_freqbaseline.m ft_statistics_montecarlo.m private/clusterstat.m private/findcluster.m statfun/ft_statfun_depsamplesT.m ft_freqstatistics.m private/resampledesign.m ft_freqgrandaverage.m; do curl -sfL -o ft_$(basename $f) https://raw.githubusercontent.com/fieldtrip/fieldtrip/20191028/$f && echo ok $f || echo FAIL $f; done
```

**Agent calls Bash**

```bash
cd  python3 -c "
import zipfile,re,sys
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'<w:instrText[^>]*>.*?</w:instrText>','',x,flags=re.S)
x=re.sub(r'</w:p>','\n',x);print(re.sub(r'<[^>]+>','',x)[:28000])
print([ (n.filename,n.file_size) for n in z.infolist() if 'media' in n.filename])"
```

**Agent calls Bash**

```bash
cd  head -c 15000 docs/design.md; python tools/entry.py --help; cat entries/fouke-2025/requirements.in; ls schemas questions | head -30; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata']);
for c in nb['cells'][:8]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1800],'\n---')
E
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

```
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
   hypothesis on a dandiset starts from notebooks that already load the data
[... 537 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v '^ *%' ft_clusterstat.m | sed -n 1,330p
```

```
function [stat, cfg] = clusterstat(cfg, statrnd, statobs, varargin)



cfg.orderedstats = ft_getopt(cfg, 'orderedstats', 'no');
cfg.multivariate = ft_getopt(cfg, 'multivariate', 'no');
cfg.minnbchan    = ft_getopt(cfg, 'minnbchan',    0);
cfg.spmversion   = ft_getopt(cfg, 'spmversion', 'spm8');
cfg.wcm_weight   = ft_getopt(cfg, 'wcm_weight', 1);

ft_hastoolbox(cfg.spmversion, 1);

if cfg.tail~=cfg.clustertail
  ft_error('cfg.tail and cfg.clustertail should be identical')
end

channeighbstructmat = full(ft_getopt(cfg, 'connectivity', false));

needpos = cfg.tail==0 || cfg.tail== 1;
needneg = cfg.tail==0 || cfg.tail==-1;
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v '^ *%' ft_findcluster.m; grep -v '^ *%' ft_ft_specest_wavelet.m | sed -n 1,220p
```

```
function [cluster, total] = findcluster(onoff, spatdimneighbstructmat, varargin)



spatdimlength = size(onoff, 1);
nfreq = size(onoff, 2);
ntime = size(onoff, 3);

if length(size(spatdimneighbstructmat))~=2 || ~all(size(spatdimneighbstructmat)==spatdimlength)
  ft_error('invalid dimension of spatdimneighbstructmat');
end

minnbchan=0;
if length(varargin)==1
    minnbchan=varargin{1};
end
if length(varargin)==2
    spatdimneighbselmat=varargin{1};
    minnbchan=varargin{2};
end
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v '^ *%' ft_ft_freqanalysis.m | sed -n 330,900p
```

```
ntaper = ones(1,numel(foi));
      spectrum = reshape(spectrum,[1 nchan numel(foi) numel(toi)]);
      
    case 'hilbert'
      [spectrum,foi,toi] = ft_specest_hilbert(dat, time, 'timeoi', cfg.toi, 'filttype', cfg.filttype, 'filtorder', cfg.filtorder, 'filtdir', cfg.filtdir, 'width', cfg.width, options{:}, 'feedback', fbopt);
      hastime = true;
      ntaper = ones(1,numel(foi));
      spectrum = reshape(spectrum,[1 nchan numel(foi) numel(toi)]);
      
    case 'neuvar'
      [spectrum,foi] = ft_specest_neuvar(dat, time, options{:}, 'feedback', fbopt);
      hastime = false;
      ntaper = ones(1,numel(foi));
      
  end % switch
  
  maxtap = max(ntaper);
  nfoi   = numel(foi);
  if hastime
    ntoi = numel(toi);
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "correcttail\|prb_\|numrandomization" ft_ft_statistics_montecarlo.m | head -60; grep -v '^ *%' ft_ft_freqbaseline.m | sed -n 90,330p; grep -v '^ *%' ft_ft_statfun_depsamplesT.m | tail -80; python3 cat.py code/TrialFunction | head -330
```

```
20:%   cfg.numrandomization = number of randomizations, can be 'all'
24:%   cfg.correcttail      = string, correct p-values or alpha-values when doing a two-sided test, 'alpha','prob' or 'no' (default = 'no')
131:cfg.correcttail  = ft_getopt(cfg, 'correcttail',  'no');
135:if strcmp(cfg.correcttail, 'yes')
136:  ft_error('cfg.correcttail = ''yes'' is not allowed, use either ''prob'', ''alpha'' or ''no''')
183:% for backward compatibility and other warnings relating correcttail
185:  ft_warning('cfg.correctp has been renamed to cfg.correcttail and the options have been changed')
186:  disp('setting cfg.correcttail to ''prob''')
187:  cfg.correcttail = 'prob';
190:  cfg = ft_checkconfig(cfg, 'renamed', {'correctp', 'correcttail'});
192:if strcmp(cfg.correcttail,'no') && cfg.tail==0 && cfg.alpha==0.05
293:  prb_pos   = zeros(size(statobs));
294:  prb_neg   = zeros(size(statobs));
334:      prb_pos = prb_pos + (statobs<max(statrand(:)));
335:      prb_neg = prb_neg + (statobs>min(statrand(:)));
340:      prb_pos = prb_pos + (statobs<statrand);
341:      prb_neg = prb_neg + (statobs>statrand);
351:  if ~isequal(cfg.numrandomization, 'all')
354:    prb_pos = prb_pos + 1;
355:    prb_neg = prb_neg + 1;
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q v --python 3.12 && uv pip install -q --python v/bin/python numpy scipy pandas matplotlib requests statsmodels pymatreader mat73 openpyxl ipykernel numba && cat > t1.py <<'E'
import json,io,urllib.request,scipy.io as sio,time,resource,numpy as np
d=json.load(open('files.json'));U={x['filename']:x for x in d['files']}
g=lambda k:urllib.request.urlopen(U[k]['urls'][0]).read()
n=sio.loadmat(io.BytesIO(g('code/neighbours.mat')),squeeze_me=True);print(n.keys());nb=n['neighbours'];print(len(nb));[print(x['label'],list(np.atleast_1d(x['neighblabel']))) for x in nb]
t=time.time();b=g('derivatives/EEGPreprocessedDataTableStudy/sub-01/ProcessedData/data_ica.mat');print(time.time()-t)
print(sio.whosmat(io.BytesIO(b)))
m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False,variable_names=['trialinfo','label','fsample','time','sampleinfo','cfg']);print(time.time()-t,m.keys())
print(m['trialinfo'].shape,m['trialinfo'][:3],m.get('fsample'),list(m['label']),m['time'].shape)
L=[(x[0],x[-1],len(x)) for x in m['time']];print(L[:5],min(l[1] for l in L),max(l[1] for l in L))
c=m['cfg'];
def show(c,i=0):
  if i>4:return
  for k in c._fieldnames:
    v=getattr(c,k); s=repr(v)[:150] if not hasattr(v,'_fieldnames') else ''
    if k not in('callinfo','version'):print('  '*i,k,s)
    if hasattr(v,'_fieldnames') and k not in('callinfo','version','elec','layout'):show(v,i+1)
show(c)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python t1.py
```

```
dict_keys(['__header__', '__version__', '__globals__', 'RESTOREDEFAULTPATH_EXECUTED', 'cfg', 'layout_64WG', 'neighbours'])
59
Fp1 ['AF7', 'AF3', 'Fpz', 'AFz']
AF7 ['Fp1', 'AF3', 'F3', 'F5', 'F7']
AF3 ['Fp1', 'AF7', 'F1', 'F3', 'F5', 'AFz', 'Fpz']
F1 ['AF3', 'F3', 'FC1', 'AFz', 'Fz', 'FCz', 'FC3']
F3 ['AF7', 'AF3', 'F1', 'F5', 'FC5', 'FC3', 'FC1']
F5 ['AF7', 'AF3', 'F3', 'F7', 'FT7', 'FC5', 'FC3']
F7 ['AF7', 'F5', 'FT7', 'FC5']
FT7 ['F5', 'F7', 'FC5', 'C5', 'T7']
FC5 ['F3', 'F5', 'F7', 'FT7', 'FC3', 'C3', 'C5', 'T7']
FC3 ['F3', 'F5', 'FC5', 'FC1', 'C1', 'C3', 'C5', 'F1']
FC1 ['F1', 'F3', 'FC3', 'C1', 'C3', 'FCz', 'Cz', 'Fz']
C1 ['FC3', 'FC1', 'C3', 'CP3', 'CP1', 'Cz', 'FCz', 'CPz']
C3 ['FC5', 'FC3', 'FC1', 'C1', 'C5', 'CP5', 'CP3', 'CP1']
C5 ['FT7', 'FC5', 'FC3', 'C3', 'T7', 'TP7', 'CP5', 'CP3']
T7 ['FT7', 'FC5', 'C5', 'TP7', 'CP5']
TP7 ['C5', 'T7', 'CP5', 'P5', 'P7', 'P9']
CP5 ['C3', 'C5', 'T7', 'TP7', 'CP3', 'P3', 'P5', 'P7']
CP3 ['C1', 'C3', 'C5', 'CP5', 'CP1', 'P3', 'P5', 'P1']
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v '^ *%' ft_clusterstat.m | sed -n 330,440p; curl -sL https://raw.githubusercontent.com/fieldtrip/fieldtrip/20191028/private/channelconnectivity.m | grep -v '^%' | head -60; cat > osf.py <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u))
def walk(u,p=''):
  while u:
    d=g(u)
    for x in d['data']:
      a=x['attributes']
      if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'],p+a['name']+'/')
      else: print(p+a['name'],a['size'],a['current_version'],a['extra']['hashes']['sha256'][:12],x['links']['download'],a['date_modified'][:10])
    u=d['links'].get('next')
for n in ('h89tz','s9xmu'):
  print('##',n)
  try: walk(f'https://api.osf.io/v2/nodes/{n}/files/osfstorage/?page[size]=100')
  except Exception as e: print('ERR',e)
E
timeout 100 python3 osf.py | grep -v -i "\.png\|\.mp4\|\.prefab\|\.meta" | head -120
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh.py <<'E'
import json,io,re,urllib.request,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
d=json.load(open('files.json'));U={x['filename']:x for x in d['files']}
ks=[k for k in U if k.endswith('trial_results.csv')]
def g(k): 
  x=pd.read_csv(io.BytesIO(urllib.request.urlopen(U[k]['urls'][0]).read()));x['sub']=re.search(r'sub-(\d+)/',k)[1];x['cue']='stick' if 'STICK' in k else 'avatar';return x
with T(12) as p: D=pd.concat(p.map(g,ks))
D.to_pickle('beh.pkl')
print(D.head(3).T); print(D.dtypes)
print(D.groupby(['cue','block_num']).size()); m=D[D.block_num==2]
c=m.groupby(['sub','cue','Congruence']).size().unstack([1,2]);print(c[(c!=56).any(axis=1)])
for v in ['Congruence','Gaze','ItemSide','SameLoc','correctLoc','correctState','session_num','experiment']: print(m[v].value_counts(dropna=False).to_dict())
print(m[['ResponseTimeLocation','ResponseTimeStatus']].describe())
from scipy import stats
for col,rt in (('correctLoc','ResponseTimeLocation'),('correctState','ResponseTimeStatus')):
  for name,f in (('acc',lambda q:q.groupby(['sub','cue','Congruence'])[col].mean()),('rtmean',lambda q:q[q[col].astype(bool)].groupby(['sub','cue','Congruence'])[rt].mean()),('rtmed',lambda q:q[q[col].astype(bool)].groupby(['sub','cue','Congruence'])[rt].median())):
    w=f(m).unstack([1,2]);print(col,name,w.mean().round(4).to_dict()); a=w.values; cols=list(w.columns)
    s=lambda t:w[t]
    C=[c for c in m.Congruence.unique() if c.lower().startswith('c')][0]; I=[c for c in m.Congruence.unique() if c!=C][0]
    av,ai,sv,si=w['avatar'][C],w['avatar'][I],w['stick'][C],w['stick'][I]
    for nm,x in (('cue',av+ai-sv-si),('val',av+sv-ai-si),('int',av-ai-sv+si),('soc',av-ai),('non',sv-si)):
      t=stats.ttest_1samp(x,0);print('  ',nm,'F=%.3f t=%.3f p=%.4f'%(t.statistic**2,t.statistic,t.pvalue))
E
v/bin/python beh.py
```

Result: the fetched text is not kept.

```
0  ...                                                  2
directory                                        TableStudy/P_150/S002  ...                              TableStudy/P_150/S002
experiment                                                  TableStudy  ...                                         TableStudy
ppid                                                             P_150  ...                                              P_150
session_num                                                          2  ...                                                  2
trial_num                                                            1  ...                                                  3
block_num                                                            1  ...                                                  1
trial_num_in_block                                                   1  ...                                                  3
start_time                                                    17.53887  ...                                           42.00475
end_time                                                       29.7429  ...                                           53.04323
correctState                                                      True  ...                                               True
correctLoc                                                        True  ...                                               True
Condition             Congruent: gaze Right items Right Location dif    ...  Incongruent: gaze left items right Location same 
Congruence                                                   Congruent  ...                                        Incongruent
Gaze                                                             Right  ...                                               Left
ItemSide                                                         Right  ...                                              Right
SameLoc                              
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/gregory-2021; cat > entries/gregory-2021/vrwm.py <<'E'
"""Loading and measures for the virtual reality working memory EEG data of OpenNeuro ds003702.

Gregory, Wang & Kessler (2021), Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsab123.

The snapshot holds, for 47 participants, the authors' own cleaned EEG epochs
(derivatives/EEGPreprocessedDataTableStudy/sub-XX/ProcessedData/data_ica.mat, a FieldTrip structure),
their MATLAB scripts (code/), and, for 49 participants, one table of trials per cue type. Files are
read from the snapshot into memory; nothing is written to disk.

Where the parameters come from ("script" is code/Analysis_MatlabScript_Fieldtrip.txt in the snapshot,
the paper's own analysis code, which the Methods name):

- Cleaned data: the authors' data_ica.mat, reading (a) of E1 in the claims file.
- Wavelets: Morlet, three cycles, 1 Hz steps, 50 ms steps (Methods, Time-frequency analysis; script,
  cfg.width = 3, cfg.toi = -0.7:0.05:6.0). The kernel follows FieldTrip 20191028, the version the
  Methods name (specest/ft_specest_wavelet.m): Gaussian of s.d. 3 / (2 pi f) cut at 3 s.d., no value
  where the kernel passes the end of a trial, each trial's mean removed first (ft_freqanalysis
  default). A time point's average is over the trials that have a value there (ft_freqanalysis).
  Only 3 to 12 Hz are computed, the two bands the claims use.
- Baseline: decibel, -0.5 to -0.1 s, on the trial average (Methods; script). Theta 3 to 7 Hz and
  alpha 8 to 12 Hz, mean of the decibel values over the band (Methods; script, avgoverfreq).
- Cluster test (script; FieldTrip private/clusterstat.m and private/findcluster.m): dependent
  samples t, 5000 permutations within participants, cluster-forming threshold
  "nonparametric_common" at 0.05 two-sided (the 2.5% and 97.5% points of all permuted t values
  pooled), minimum of 2 neighbouring channels (minnbchan = 2), sum of t, neighbours from the
  snapshot's code/neighbours.mat. P of a cluster is that of its own tail.
- ERP: baseline 200 to 0 ms before the cue shift at 3 s, electrodes and windows as in the
  supplement (ERP analysis).
"""

from __future__ import annotations

import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import stats

DATASET, SNAPSHOT = "ds003702", "1.0.2"
PROCESSED = "derivatives/EEGPreprocessedDataTableStudy/sub-{}/ProcessedData/data_ica.mat"
BEHAVIOUR = "derivatives/BehaviouralData_TableStudyVR/"

FSAMPLE = 500.0
FREQS = np.arange(3, 13)                          # Hz; theta 3-7, alpha 8-12
TOI = np.round(np.arange(-14, 121) * 0.05, 2)     # script: -0.7:0.05:6.0
WIDTH, GWIDTH = 3, 3                              # cycles; kernel half-length in s.d. (FieldTrip default)
BASELINE = (-0.5, -0.1)
BANDS = {"theta": (3, 7), "alpha": (8, 12)}
KEEP_S = (-1.0, 6.75)                             # what the wavelets up to 6 s need
ERP_S = (2.5, 5.5)
CUES = {1: "stick", 2: "avatar"}                  # code/TrialInformationEEGProcessedData.txt, column 6
N_PERM = 5000

ANTERIOR = ("Fp1 Fpz Fp2 AF7 AF3 AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 "
            "FT8").split()                        # Figure 3 legend
POSTERIOR = ("TP7 CP5 CP3 CP1 CP2 CP4 CP6 TP8 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 "
             "O1 Oz O2").split()                  # Figure 3 legend
SOCIAL_CLUSTER = "CP1 P3 Pz POz P1 P2 PO3 Oz".split()             # Figure 4 legend
NONSOCIAL_CLUSTER = "Pz POz O1 O2 PO5 PO3 PO4 PO6 Oz".split()     # Figure 4 legend
SCRIPT_OCCIPITAL = ("P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 O1 Oz O2").split()  # script
ERP_SETS = {                                      # supplement, ERP analysis: left, right, window (s)
    "EDAN": (["P7", "PO7"], ["P8", "PO8"], (0.2, 0.3)),
    "ADAN": (["F5", "F7", "FC5", "FT7"], ["F6", "F8", "FC6", "FT8"], (0.3, 0.5))}


# ---------------------------------------------------------------- reading the snapshot

def list_files() -> dict[str, dict]:
    """Every file of the snapshot: name -> size, id (checksum) and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, SNAPSHOT))
    reply = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    reply.raise_for_status()
    files = reply.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_bytes(entry: dict, tries: int = 4) -> bytes:
    """A file's content, checked against the checksum in its id."""
    for attempt in range(tries):
        try:
            data = requests.get(entry["urls"][0], timeout=300).content
            key = entry["id"]
            if key.startswith("MD5E"):
                ok = hashlib.md5(data).hexdigest() == key.split("--")[1].split(".")[0]
            else:
                ok = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == key
            if ok:
                return data
            problem = "checksum differs"
        except requests.RequestException as error:
            problem = repr(error)
        time.sleep(3 * (attempt + 1))
    raise OSError(f"{entry['filename']}: {problem}")


def load_behaviour(files: dict) -> pd.DataFrame:
    """Every trial of the 98 trial tables, practice included (block_num 1; the main block is 2)."""
    names = sorted(k for k in files if k.endswith("_trial_results.csv"))

    def one(name):
        table = pd.read_csv(io.BytesIO(read_bytes(files[name])))
        table["sub"] = re.search(r"/sub-(\d+)/", name)[1]
        table["cue"] = "stick" if "_STICK_" in name else "avatar"
        return table

    with ThreadPoolExecutor(12) as pool:
        return pd.concat(pool.map(one, names), ignore_index=True)


def neighbour_matrix(files: dict, labels: list[str]) -> np.ndarray:
    """Which of `labels` are neighbours, from the authors' code/neighbours.mat."""
    mat = sio.loadmat(io.BytesIO(read_bytes(files["code/neighbours.mat"])), squeeze_me=True)
    out = np.zeros((len(labels), len(labels)), bool)
    index = {c: i for i, c in enumerate(labels)}
    for row in mat["neighbours"]:
        for other in np.atleast_1d(row["neighblabel"]):
            if str(row["label"]) in index and str(other) in index:
                out[index[str(row["label"])], index[str(other)]] = True
    return out


# ---------------------------------------------------------------- one participant's EEG

def wavelet_matrix(freq: float, n_keep: int) -> tuple[np.ndarray, np.ndarray, int]:
    """Kernels as columns (one per time of TOI) over the kept samples, the 1-based sample of each
    time, and the kernel length, as ft_specest_wavelet places them."""
    st = WIDTH / (2 * np.pi * freq)
    half = np.arange(0, int(np.floor(2 * GWIDTH * st * FSAMPLE + 1e-9)) + 1) / FSAMPLE - GWIDTH * st
    n = len(half)
    taper = np.exp(-half**2 / (2 * st**2)) / np.sqrt(st * np.sqrt(np.pi))
    kernel = taper * np.exp(1j * 2 * np.pi * freq / FSAMPLE * (np.arange(n) - (n - 1) / 2))
    kernel = kernel * np.sqrt(2 / FSAMPLE)
    boi = np.round(TOI * FSAMPLE).astype(int) + int(round(FSAMPLE)) + 1     # trials start at -1 s
    matrix = np.zeros((n_keep, len(TOI)), complex)
    for j, b in enumerate(boi):
        first = (b - 1) - n // 2
        rows = np.arange(first, first + n)
        ok = (rows >= 0) & (rows < n_keep)
        matrix[rows[ok], j] = kernel[ok]
    return matrix, boi, n


def _removed_components(cfg) -> int | None:
    for name in ("component",):
        if hasattr(cfg, name):
            return int(np.size(getattr(cfg, name)))
    return None


def load_participant(args) -> dict:
    """Condition sums of wavelet power and of the ERP for one participant.

    Cells are cue (stick, avatar) x validity (valid, invalid) x location answer (wrong, correct) for
    power, and cue x direction (left, right) x answer for the ERP. Sums with their trial counts let
    every joining of trials be made later.
    """
    sub, entry = args
    raw = read_bytes(entry)
    mat = sio.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False,
                      variable_names=["trialinfo", "label", "fsample", "time", "sampleinfo", "cfg", "trial"])
    del raw
    info = np.asarray(mat["trialinfo"], float)
    trials, times = mat.pop("trial"), mat["time"]
    n_keep = int(round((KEEP_S[1] - KEEP_S[0]) * FSAMPLE)) + 1
    n_trials, n_ch = len(trials), trials[0].shape[0]
    X = np.zeros((n_trials, n_ch, n_keep), np.float32)
    lengths = np.array([t.shape[1] for t in trials])
    mean_ref, sds = 0.0, []
    erp = np.zeros((n_trials, n_ch, int(round((ERP_S[1] - ERP_S[0]) * FSAMPLE)) + 1), np.float32)
    e0 = int(round((ERP_S[0] + 1) * FSAMPLE))
    for i in range(n_trials):
        x = np.asarray(trials[i], float)
        mean_ref = max(mean_ref, float(np.abs(x.mean(0)).max()))
        sds.append(x.std())
        erp[i] = x[:, e0:e0 + erp.shape[2]]
        x = x - x.mean(1, keepdims=True)
        m = min(n_keep, x.shape[1])
        X[i, :, :m] = x[:, :m]
        trials[i] = None
    cue, validity = info[:, 5].astype(int) - 1, info[:, 3].astype(int) - 1
    direction, correct = (info[:, 6].astype(int) - 1) % 2, (info[:, 15] == 1).astype(int)
    cell = cue * 4 + validity * 2 + correct
    power = np.zeros((8, n_ch, len(FREQS), len(TOI)))
    count = np.zeros((8, len(FREQS), len(TOI)), int)
    flat = X.reshape(-1, n_keep)
    for f, freq in enumerate(FREQS):
        W, boi, n = wavelet_matrix(freq, n_keep)
        valid = (boi[None] >= n / 2) & (boi[None] < lengths[:, None] - n / 2)
        p = (flat @ W.real.astype(np.float32))**2 + (flat @ W.imag.astype(np.float32))**2
        p = p.reshape(n_trials, n_ch, len(TOI)) * valid[:, None]
        for c in range(8):
            power[c, :, f] = p[cell == c].sum(0, dtype=float)
            count[c, f] = valid[cell == c].sum(0)
    erp_cell = cue * 4 + direction * 2 + correct
    erp_sum = np.stack([erp[erp_cell == c].sum(0, dtype=float) for c in range(8)])
    return {"sub": sub, "labels": [str(c) for c in mat["label"]], "info": info, "lengths": lengths,
            "start": np.array([t[0] for t in times]), "end": np.array([t[-1] for t in times]),
            "sampleinfo": np.asarray(mat["sampleinfo"]), "fsample": float(mat["fsample"]),
            "max_abs_channel_mean": mean_ref, "sd": float(np.median(sds)), "max_trial_sd": float(max(sds)),
            "components_removed": _removed_components(mat["cfg"]),
            "power": power.reshape(2, 2, 2, n_ch, len(FREQS), len(TOI)),
            "count": count.reshape(2, 2, 2, len(FREQS), len(TOI)),
            "erp": erp_sum.reshape(2, 2, 2, n_ch, -1),
            "erp_n": np.bincount(erp_cell, minlength=8).reshape(2, 2, 2),
            "fingerprint": hashlib.md5(X[0, :, :2000].tobytes()).hexdigest()}


def load_eeg(files: dict, subs: list[str] | None = None, workers: int = 3) -> list[dict]:
    """Every participant with processed EEG, a few at a time (about 1.5 GB each while loading)."""
    if subs is None:
        subs = sorted(re.search(r"sub-(\d+)/Proc", k)[1] for k in files if k.endswith("data_ica.mat"))
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_participant, [(s, files[PROCESSED.format(s)]) for s in subs]))


# ---------------------------------------------------------------- time-frequency measures

def decibel(power: np.ndarray) -> np.ndarray:
    """Decibel change from the mean power of the baseline (last axis is TOI)."""
    base = (TOI >= BASELINE[0] - 1e-9) & (TOI <= BASELINE[1] + 1e-9)
    return 10 * np.log10(power / np.nanmean(power[..., base], axis=-1, keepdims=True))


def band_power(people: list[dict], band: str, cue: str, validity: str = "pooled",
               answers: str = "correct") -> np.ndarray:
    """Band power in dB, participants x channels x times.

    validity: 'valid', 'invalid', 'pooled' (all trials averaged together, as the script does) or
    'mean' (the mean of the valid and the invalid averages). answers: 'correct' or 'all'.
    """
    if validity == "mean":
        return (band_power(people, band, cue, "valid", answers)
                + band_power(people, band, cue, "invalid", answers)) / 2
    c = list(CUES.values()).index(cue)
    v = {"valid": [0], "invalid": [1], "pooled": [0, 1]}[validity]
    a = [1] if answers == "correct" else [0, 1]
    low, high = BANDS[band]
    freqs = (FREQS >= low) & (FREQS <= high)
    out = []
    for p in people:
        total = p["power"][c][np.ix_(v, a)].sum((0, 1))
        n = p["count"][c][np.ix_(v, a)].sum((0, 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            out.append(decibel(total / n)[:, freqs].mean(1))
    return np.stack(out)


def window(low: float, high: float) -> np.ndarray:
    return np.flatnonzero((TOI >= low - 1e-9) & (TOI <= high + 1e-9))


# ---------------------------------------------------------------- cluster permutation test

@numba.njit(cache=False)
def _label(on, neighbours, min_neighbours):
    """Clusters of a channels x times mask: same channel at adjacent times, or neighbouring channels
    at the same time. Points with too few neighbouring channels are first removed, repeatedly."""
    n_ch, n_t = on.shape
    on = on.copy()
    if min_neighbours > 0:
        removed = True
        while removed:
            drop = np.zeros_like(on)
            removed = False
            for t in range(n_t):
                for c in range(n_ch):
                    if on[c, t]:
                        k = 0
                        for d in range(n_ch):
                            if neighbours[c, d] and on[d, t]:
                                k += 1
                        if k < min_neighbours:
                            drop[c, t] = True
                            removed = True
            for t in range(n_t):
                for c in range(n_ch):
                    if drop[c, t]:
                        on[c, t] = False
    labels = np.zeros((n_ch, n_t), np.int64)
    stack = np.empty((n_ch * n_t, 2), np.int64)
    current = 0
    for c0 in range(n_ch):
        for t0 in range(n_t):
            if on[c0, t0] and labels[c0, t0] == 0:
                current += 1
                labels[c0, t0] = current
                stack[0] = (c0, t0)
                top = 1
                while top:
                    top -= 1
                    c, t = stack[top]
                    for s in (t - 1, t + 1):
                        if 0 <= s < n_t and on[c, s] and labels[c, s] == 0:
                            labels[c, s] = current
                            stack[top] = (c, s)
                            top += 1
                    for d in range(n_ch):
                        if neighbours[c, d] and on[d, t] and labels[d, t] == 0:
                            labels[d, t] = current
                            stack[top] = (d, t)
                            top += 1
    return labels, current


@numba.njit(cache=False)
def _extremes(t_maps, low, high, neighbours, min_neighbours):
    """Largest positive and most negative cluster sum of each permuted map."""
    n = t_maps.shape[0]
    out = np.zeros((n, 2))
    for i in range(n):
        for side in range(2):
            on = t_maps[i] >= high if side == 0 else t_maps[i] <= low
            labels, k = _label(on, neighbours, min_neighbours)
            sums = np.zeros(k + 1)
            for c in range(on.shape[0]):
                for t in range(on.shape[1]):
                    if labels[c, t]:
                        sums[labels[c, t]] += t_maps[i, c, t]
            if k:
                out[i, side] = sums[1:].max() if side == 0 else sums[1:].min()
    return out


def _t(diff: np.ndarray) -> np.ndarray:
    return diff.mean(0) / (diff.std(0, ddof=1) / np.sqrt(len(diff)))


def cluster_test(a: np.ndarray, b: np.ndarray, neighbours: np.ndarray, seed: int,
                 min_neighbours: int = 2, threshold: str = "common", n_perm: int = N_PERM) -> dict:
    """a against b (participants x channels x times), paired. Clusters are sorted by P; `p` is the
    P of the cluster's own tail, (count + 1) / (n + 1), and is not doubled."""
    diff = a - b
    if not np.isfinite(diff).all():
        raise ValueError("missing values in the window")
    n, n_ch, n_t = diff.shape
    link = neighbours | neighbours.T
    observed = _t(diff)
    signs = np.random.default_rng(seed).integers(0, 2, (n_perm, n)) * 2.0 - 1
    flat = diff.reshape(n, -1)
    mean = signs @ flat / n
    var = ((flat**2).sum(0) - n * mean**2) / (n - 1)       # the sum of squares does not change
    maps = (mean / np.sqrt(var / n)).reshape(n_perm, n_ch, n_t)
    if threshold == "common":
        ordered = np.sort(maps, axis=None)
        low = ordered[int(round(0.025 * ordered.size)) - 1]
        high = ordered[int(round(0.975 * ordered.size)) - 1]
    else:
        high = stats.t.ppf(0.975, n - 1)
        low = -high
    null = _extremes(maps, low, high, link, min_neighbours)
    clusters = []
    for sign, on in ((1, observed >= high), (-1, observed <= low)):
        labels, k = _label(on, link, min_neighbours)
        for j in range(1, k + 1):
            mask = labels == j
            total = observed[mask].sum()
            hits = (null[:, 0] >= total).sum() if sign > 0 else (null[:, 1] <= total).sum()
            clusters.append({"sign": sign, "p": (hits + 1) / (n_perm + 1), "sum_t": float(total),
                             "mask": mask, "size": int(mask.sum())})
    clusters.sort(key=lambda c: (c["p"], -abs(c["sum_t"])))
    return {"t": observed, "clusters": clusters, "critical": (float(low), float(high))}


def smallest(result: dict, sign: int = 0) -> float:
    """Smallest cluster P, of one sign or of either; 1 when there is no cluster."""
    return min([c["p"] for c in result["clusters"] if sign in (0, c["sign"])], default=1.0)


# ---------------------------------------------------------------- 2 x 2 repeated measures

def anova_2x2(a1: np.ndarray, a2: np.ndarray, b1: np.ndarray, b2: np.ndarray) -> pd.DataFrame:
    """Repeated-measures ANOVA with factors A (a, b) and B (1, 2); one value per participant and cell.
    With two levels each effect is the square of a paired t."""
    rows = {}
    for name, x in (("A", a1 + a2 - b1 - b2), ("B", a1 + b1 - a2 - b2), ("AxB", a1 - a2 - b1 + b2)):
        x = np.asarray(x, float)
        t = x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))
        df = len(x) - 1
        rows[name] = {"F": t**2, "df": df, "p": 2 * stats.t.sf(abs(t), df), "eta_p2": t**2 / (t**2 + df),
                      "contrast": x.mean() / (1 if name == "AxB" else 2)}
    return pd.DataFrame(rows).T


# ---------------------------------------------------------------- ERP

def erp_means(people: list[dict], component: str, answers: str = "correct",
              reference_s: float = 3.0) -> dict[tuple[str, str], np.ndarray]:
    """Mean amplitude per participant, by cue and laterality ('ipsi', 'contra' to the cued side).

    ipsi: left electrodes for leftward cues with right electrodes for rightward cues; contra: the
    opposite pairing (supplement, ERP analysis). Baseline 200 to 0 ms before the cue shift.
    """
    left, right, (start, stop) = ERP_SETS[component]
    t = ERP_S[0] + np.arange(people[0]["erp"].shape[-1]) / FSAMPLE - reference_s
    base = (t >= -0.2 - 1e-9) & (t <= 1e-9)
    span = (t >= start - 1e-9) & (t <= stop + 1e-9)
    a = [1] if answers == "correct" else [0, 1]
    out = {}
    for c, cue in enumerate(CUES.values()):
        ipsi, contra = [], []
        for p in people:
            index = {ch: i for i, ch in enumerate(p["labels"])}
            waves = [p["erp"][c, d][a].sum(0) / p["erp_n"][c, d][a].sum() for d in (0, 1)]
            amp = [w[:, span].mean(1) - w[:, base].mean(1) for w in waves]
            L, R = [index[x] for x in left], [index[x] for x in right]
            ipsi.append((amp[0][L].mean() + amp[1][R].mean()) / 2)
            contra.append((amp[0][R].mean() + amp[1][L].mean()) / 2)
        out[cue, "ipsi"], out[cue, "contra"] = np.array(ipsi), np.array(contra)
    return out
E
cd $TMPDIR; cat > t2.py <<'E'
import sys,time,resource;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v,numpy as np
if __name__=='__main__':
  F=v.list_files();t=time.time();P=v.load_eeg(F,['01'],1);print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
  p=P[0];print({k:(x if not hasattr(x,'shape') else x.shape) for k,x in p.items()})
  # check vs reference FFT implementation
  rng=np.random.default_rng(0);N=8192;x=rng.normal(size=5626);x-=x.mean()
  for f in (3,7,12):
    st=3/(2*np.pi*f);toi=np.arange(-3*st,3*st+1e-12,1/500);n=len(toi)
    tap=np.exp(-toi**2/(2*st**2))/np.sqrt(st*np.sqrt(np.pi));ins=int(np.ceil(N/2)-n//2);w=np.zeros(N,complex)
    w[ins:ins+n]=tap*np.exp(1j*(np.arange(n)-(n-1)/2)*2*np.pi/500*f)
    d=np.fft.fftshift(np.fft.ifft(np.fft.fft(np.r_[x,np.zeros(N-len(x))])*np.conj(np.fft.fft(w))))*np.sqrt(2/500)
    W,boi,nn=v.wavelet_matrix(f,3876);r=abs(x[:3876]@W)**2;print(f,n,nn,np.nanmax(abs(r-abs(d[boi-1])**2)/r))
E
v/bin/python t2.py
```

```
13.183957576751709 1.289584
{'sub': '01', 'labels': ['Fp1', 'Fpz', 'Fp2', 'F7', 'F3', 'Fz', 'F4', 'F8', 'FC5', 'FC1', 'FC2', 'FC6', 'T7', 'C3', 'Cz', 'C4', 'T8', 'CP5', 'CP1', 'CP2', 'CP6', 'P7', 'P3', 'Pz', 'P4', 'P8', 'POz', 'O1', 'O2', 'AF7', 'AF3', 'AF4', 'AF8', 'F5', 'F1', 'F2', 'F6', 'FC3', 'FCz', 'FC4', 'C5', 'C1', 'C2', 'C6', 'CP3', 'CP4', 'P5', 'P1', 'P2', 'P6', 'PO5', 'PO3', 'PO4', 'PO6', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'Oz'], 'info': (224, 17), 'lengths': (224,), 'start': (224,), 'end': (224,), 'sampleinfo': (224, 2), 'fsample': 500.0, 'max_abs_channel_mean': 8.224386563403537e-14, 'sd': 4.211507099436693, 'max_trial_sd': 7.172271884845743, 'components_removed': 23, 'power': (2, 2, 2, 61, 10, 135), 'count': (2, 2, 2, 10, 135), 'erp': (2, 2, 2, 61, 1501), 'erp_n': (2, 2, 2), 'fingerprint': 'ea20421fb3cc3006a0564fd3c496a918'}
3 478 478 2.9134786769693296e-14
7 205 205 3.7122611740861875e-14
12 120 120 2.958180909723125e-14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > load.py <<'E'
import os;os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,pickle;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
if __name__=='__main__':
  t=time.time();F=v.list_files();P=v.load_eeg(F,None,4);pickle.dump(P,open('people.pkl','wb'));print(len(P),time.time()-t)
E
v/bin/python load.py; date -u; free -g | head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh2.py <<'E'
import sys,io,json,urllib.request,pandas as pd,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
F=v.list_files();c=pd.read_csv(io.BytesIO(v.read_bytes(F[v.BEHAVIOUR+'dataTablestudyBehaviouralVRCollated.csv'])))
print(c.shape, c.Gender.value_counts().to_dict(), c.Age.mean(), c['sub'].tolist())
for a,s in (('LocAv','loc'),('StatAv','stat')): print(s,v.anova_2x2(c['PeopleCong'+a],c['PeopleIncong'+a],c['StickCong'+a],c['StickIncong'+a]))
D=pd.read_pickle('beh.pkl');m=D[D.block_num==2].copy()
for col,a in (('correctLoc','LocAv'),('correctState','StatAv')):
  w=m.groupby(['sub','cue','Congruence'])[col].mean().unstack([1,2]);w.index=w.index.astype(int);x=c.set_index('sub')
  for p,q in (('People','avatar'),('Stick','stick')):
    for k,l in (('Cong','Congruent'),('Incong','Incongruent')):
      d=(x[p+k+a]-w[(q,l)]);print(p,k,a,'max diff',d.abs().max(), d[d.abs()>.006].to_dict())
# duplicates
seq=m.sort_values(['sub','cue','trial_num']).groupby(['sub','cue'])[['correctLoc','correctState']].apply(lambda g:tuple(g.values.ravel()));print('dup answer seqs',seq.duplicated().sum())
rt=m.sort_values(['sub','cue','trial_num']).groupby(['sub','cue']).ResponseTimeLocation.apply(tuple);print('dup rt',rt.duplicated().sum())
print(D[D.block_num==1].groupby(['sub','cue']).size().loc[lambda s:s!=10])
print(m[['Condition','ConditionNumber','Gaze','ItemSide','Congruence','SameLoc']].drop_duplicates().to_string())
print((m.ResponseTimeLocation>10).sum(),(m.ResponseTimeStatus>10).sum())
g=lambda i:urllib.request.urlopen(f'https://osf.io/download/{i}/').read()
import os
for i in ('g87vm','cs7nv','8e6dw','wnt56'):
  b=g(i);print(i,len(b));print(b.decode('utf8','replace')[:3600])
E
v/bin/python beh2.py
```

```
47 188.82389736175537
Wed Dec 30 06:29:59 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           2           8           0           5          13
Shell cwd was reset to
```

```
(49, 31) {'Female': 33, 'Male': 16} 20.93877551020408 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 45, 46, 47, 48, 49, 50]
loc             F    df         p    eta_p2  contrast
A    0.958700  48.0  0.332424  0.019582 -0.010204
B    0.397838  48.0  0.531200  0.008220 -0.003469
AxB  8.958347  48.0  0.004354  0.157279  0.020816
stat             F    df         p    eta_p2  contrast
A    0.057752  48.0  0.811109  0.001202 -0.002449
B    6.195938  48.0  0.016324  0.114325  0.021006
AxB  0.141743  48.0  0.708214  0.002944  0.006093
People Cong LocAv max diff 0.0050000000000000044 {}
People Incong LocAv max diff 0.0050000000000000044 {}
Stick Cong LocAv max diff 0.0050000000000000044 {}
Stick Incong LocAv max diff 0.0050000000000000044 {}
People Cong StatAv max diff 4.285714005902719e-10 {}
People Incong StatAv max diff 4.285714561014231e-10 {}
Stick Cong StatAv max diff 0.0050000000000000044 {}
Stick Incong StatAv max diff 0.0050000000000000044 {}
dup answer seqs 0
dup rt 0
sub  cue   
[... 186 more lines not kept]
```

**Agent**

The collated table in the deposit gives every printed ANOVA value exactly (8.958, 6.196 and so on). All 47 EEG participants loaded in 189 s. Next come the EEG quality checks, cluster tests and ERPs.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > st.py <<'E'
import sys,pickle,time,zlib,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));F=v.list_files();L=P[0]['labels'];N=v.neighbour_matrix(F,L)
print('labels same',all(p['labels']==L for p in P),'asym',(N!=N.T).sum())
W=lambda b,c,val,w,**k:v.band_power(P,b,c,val,**k)[:,:,v.window(*w)]
def show(name,A,B,seed=1,**k):
  t=time.time();r=v.cluster_test(A,B,k.pop('N',N),seed,**k);s=[]
  for c in r['clusters'][:3]:
    ts=np.flatnonzero(c['mask'].any(0));s.append(f"{c['sign']:+d} p={c['p']:.4f} n={c['size']} ch={c['mask'].any(1).sum()} t={ts[0]}-{ts[-1]} A={A.mean(0)[c['mask']].mean():.2f} B={B.mean(0)[c['mask']].mean():.2f}")
  print(name,k,'crit %.2f'%r['critical'][1],s,'%.1fs'%(time.time()-t),flush=True);return r
for k in ({},{'min_neighbours':0},{'threshold':'parametric'}):
  for j in ('pooled','mean'):
    for b in ('theta','alpha'):
      for w in ((2.5,3.5),(1.5,2.5)): show(f'cue {j} {b} {w}',W(b,'avatar',j,w),W(b,'stick',j,w),**k)
  for b in ('theta','alpha'):
    for w in ((3.5,4),(5,6)):
      d={}
      for c in ('avatar','stick'):
        A,B=W(b,c,'valid',w),W(b,c,'invalid',w);d[c]=A-B;show(f'val {c} {b} {w}',A,B,**k)
      if w[0]==3.5:
        show(f'int {b}',d['avatar'],d['stick'],**k)
        if b=='theta':
          for nm,S in (('union',sorted(set(v.SOCIAL_CLUSTER)|set(v.NONSOCIAL_CLUSTER))),('nonsoc',v.NONSOCIAL_CLUSTER),('common',['Pz','POz','PO3','Oz']),('script',v.SCRIPT_OCCIPITAL)):
            ix=[L.index(x) for x in S];show(f'int occ {nm}',d['avatar'][:,ix],d['stick'][:,ix],N=N[np.ix_(ix,ix)],**k)
E
v/bin/python st.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc.py <<'E'
import sys,pickle,numpy as np,pandas as pd;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));D=pd.read_pickle('beh.pkl');m=D[D.block_num==2]
rows=[]
for p in P:
  i=p['info'];cue=i[:,8];b=m[m['sub']==p['sub']]
  # match EEG trial order to behaviour via condition + accuracies
  mis=[];ms=[]
  for c,n in ((1,'stick'),(2,'avatar')):
    e=i[i[:,5]==c];q=b[b.cue==n].sort_values('trial_num')
    seqb=list(zip(q.ConditionNumber+1,q.correctLoc.astype(int),q.correctState.astype(int)))
    seqe=[(int(a),int(x),int(y)) for a,x,y in e[:,[2,15,16]]]
    if len(seqe)==112: mis.append(sum(x!=y for x,y in zip(seqb,seqe)));ms.append(np.median(abs((e[:,12]-e[:,11])/500-q.ResponseTimeLocation.values)))
    else:
      # subsequence greedy
      k=0
      for x in seqe:
        while k<112 and seqb[k]!=x:k+=1
        k+=1
      mis.append('sub' if k<=112 else 'NO');ms.append(-1)
  rows.append(dict(sub=p['sub'],n=len(i),stick=(i[:,5]==1).sum(),av=(i[:,5]==2).sum(),comp=p['components_removed'],start=(p['start'].min(),p['start'].max()),end=round(p['end'].min(),2),cueoff=np.unique(cue-p['sampleinfo'][:,0]).tolist()[:4],tgt=np.round([np.median((i[:,9]-cue)/500),((i[:,9]-cue)/500).min(),((i[:,9]-cue)/500).max()],2).tolist(),maint=round(np.median((i[:,10]-cue)/500),2),probe=round(np.median((i[:,11]-cue)/500),2),pmax=round(((i[:,11]-cue)/500).max(),2),ref=p['max_abs_channel_mean'],sd=round(p['sd'],2),maxsd=round(p['max_trial_sd'],1),mis=mis,rt=np.round(ms,3).tolist(),acc=sorted(set(i[:,15]))+sorted(set(i[:,16])),mincount=int(p['count'][...,-1].sum((2)).min())))
r=pd.DataFrame(rows);pd.set_option('display.width',300,'display.max_columns',40);print(r.drop(columns=['ref']).to_string());print(r.n.mean(),r.comp.describe(),r.ref.max(),len(set(p['fingerprint'] for p in P)))
for ans in ('correct','all'):
  for c in ('EDAN','ADAN'):
    e=v.erp_means(P,c,ans);print(ans,c,{k:round(x.mean(),4) for k,x in e.items()});print(v.anova_2x2(e['avatar','ipsi'],e['avatar','contra'],e['stick','ipsi'],e['stick','contra']))
t=lambda b,c,S,w:v.band_power(P,b,c)[:,[P[0]['labels'].index(x) for x in S]][:,:,v.window(*w)].mean()
for b in ('theta','alpha'):
  for c in ('avatar','stick'): print(b,c,'ant %.3f post %.3f'%(t(b,c,v.ANTERIOR,(3.5,4)),t(b,c,v.POSTERIOR,(3.5,4))),'shift all %.3f'%t(b,c,P[0]['labels'],(2.5,3.5)))
E
v/bin/python qc.py
```

```
labels same True asym 0
cue pooled theta (2.5, 3.5) {} crit 1.97 ['-1 p=0.0210 n=97 ch=34 t=16-20 A=-0.79 B=-0.14', '+1 p=0.2571 n=3 ch=3 t=10-10 A=-0.21 B=-0.70'] 5.0s
cue pooled theta (1.5, 2.5) {} crit 1.97 [] 0.3s
cue pooled alpha (2.5, 3.5) {} crit 1.99 ['-1 p=0.0820 n=22 ch=10 t=17-19 A=-1.77 B=-1.04', '-1 p=0.1736 n=10 ch=7 t=18-19 A=-1.08 B=-0.48', '-1 p=0.2771 n=4 ch=4 t=15-15 A=-0.84 B=-0.33'] 0.3s
cue pooled alpha (1.5, 2.5) {} crit 1.99 ['+1 p=0.1110 n=18 ch=5 t=13-17 A=-0.13 B=-0.68', '-1 p=0.2218 n=7 ch=4 t=1-2 A=-1.32 B=-0.70'] 0.3s
cue mean theta (2.5, 3.5) {} crit 2.00 ['-1 p=0.0234 n=100 ch=32 t=16-20 A=-0.74 B=-0.16', '+1 p=0.0890 n=26 ch=11 t=9-12 A=-0.14 B=-0.63'] 0.3s
cue mean theta (1.5, 2.5) {} crit 2.00 [] 0.3s
cue mean alpha (2.5, 3.5) {} crit 2.01 ['-1 p=0.0686 n=28 ch=13 t=17-19 A=-1.80 B=-1.12', '-1 p=0.1656 n=11 ch=8 t=18-19 A=-1.07 B=-0.52', '-1 p=0.2737 n=4 ch=4 t=15-15 A=-0.87 B=-0.35'] 0.3s
cue mean alpha (1.5, 2.5) {} crit 2.02 ['+1 p=0.0798 n=27 ch=8 t=12-17 A=-0.26 B=-0.80', '-1 p=0.3517 n=3 ch=3 t=1-1 A=-1.34 B=-0.77'] 0.3s
val avatar theta (3.5, 4) {} crit 1.97 ['-1 p=0.0104 n=142 ch=40 t=0-10 A=-0.03 B=0.87'] 0.2s
val stick theta (3.5, 4) {} crit 1.94 ['+1 p=0.0468 n=20 ch=8 t=2-4 A=0.38 B=-0.30', '-1 p=0.0828 n=13 ch=7 t=6-7 A=0.48 B=1.16', '-1 p=0.1928 n=6 ch=6 t=10-10 A=-0.39 B=0.15'] 0.2s
int theta {} crit 1.96 ['-1 p=0.1142 n=10 ch=6 t=2-3 A=-0.20 B=0.61'] 0.2s
int occ union {} crit 1.94 ['-1 p=0.0308 n=10 ch=6 t=2-3 A=-0.20 B=0.61'] 0.0s
int occ nonsoc {} crit 1.91 ['-1 p=0.0204 n=10 ch=6 t=2-3 A=-0.20 B=0.61'] 0.0s
int occ common {} crit 1.96 ['-1 p=0.0088 n=7 ch=4 t=2-3 A=-0.24 B=0.58'] 0.0s
int occ script {} crit 1.90 ['-1 p=0.0462 n=10 ch=6 t=2-3 A=-0.20 B=0.61'] 0.0s
val avatar theta (5, 6) {} crit 1.93 ['-1 p=0.1104 n=21 ch=10 t=0-3 A=-0.97 B=-0.32', '-1 p=0.1588 n=11 ch=5 t=1-3 A=-0.89 B=-0.32', '-1 p=0.2501 n=3 ch=3 t=11-11 A=-0.81 B=-0.21'] 0.3s
val stick theta (5, 6) {} crit 1.95 [] 0.3s
val avatar alpha (3.5, 
[... 49 more lines not kept]
```

```
sub    n  stick   av  comp         start   end   cueoff                 tgt  maint  probe  pmax     sd  maxsd       mis              rt                   acc  mincount
0   01  224    112  112  23.0  (-1.0, -1.0)  8.30  [500.0]   [3.51, 3.5, 3.52]   4.04   5.04  5.07   4.21    7.2    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
1   02  196     84  112   NaN  (-1.0, -1.0)  8.33  [500.0]   [3.51, 3.5, 3.52]   4.04   5.04  5.07   6.16   76.8  [sub, 0]   [-1.0, 0.001]  [0.0, 1.0, 0.0, 1.0]        41
2   03  224    112  112  22.0  (-1.0, -1.0)  8.69  [500.0]   [3.51, 3.5, 3.52]   4.04   5.04  5.10   6.44  126.9    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
3   04  224    112  112  16.0  (-1.0, -1.0)  8.11  [500.0]   [3.51, 3.5, 3.52]   4.04   5.04  5.07   5.57    6.8    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
4   05  224    112  112  16.0  (-1.0, -1.0)  7.62  [500.0]   [3.51, 3.5, 3.52]   4.03   5.04  5.06   8.21   13.1    [0, 0]  [0.001, 0.002]  [0.0, 1.0, 0.0, 1.0]        56
5   06  224    112  112   4.0  (-1.0, -1.0)  7.45  [500.0]    [3.5, 3.5, 3.52]   4.04   5.04  5.07   6.00   12.4    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
6   07  176    112   64   NaN  (-1.0, -1.0)  7.50  [500.0]   [3.51, 3.5, 3.52]   4.03   5.04  5.07   6.11   45.7  [0, sub]   [0.001, -1.0]  [0.0, 1.0, 0.0, 1.0]        30
7   09  224    112  112   9.0  (-1.0, -1.0)  7.62  [500.0]    [3.5, 3.5, 3.52]   4.04   5.04  5.07   4.55    7.0    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
8   10  224    112  112  15.0  (-1.0, -1.0)  7.54  [500.0]  [3.51, 3.49, 3.52]   4.04   5.04  5.06   5.56   15.8    [0, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
9   11  224    112  112  22.0  (-1.0, -1.0)  7.70  [500.0]   [3.51, 3.5, 3.52]   4.04   5.04  5.07   7.59   18.6    [1, 0]  [0.001, 0.001]  [0.0, 1.0, 0.0, 1.0]        56
10  12  224    112  112  18.0  (-1.0, -1.0)  7.58  [500.0]   [3.5, 3.49, 3.52]   4.04   5.04  5.06   7.32    9.7    [0, 0]
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p docx; python3 -I - <<'E'
import zipfile
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
for i in range(1,9):
  for e in('png','emf'):
    n=f'word/media/image{i}.{e}'
    if n in z.namelist(): open(f'docx/image{i}.{e}','wb').write(z.read(n))
E
cat > osf2.py <<'E'
import json,urllib.request
g=lambda u:json.load(urllib.request.urlopen(u))
for n in ('s9xmu','h89tz','4amb6'):
  try:
    d=g(f'https://api.osf.io/v2/nodes/{n}/');print(n,d['data']['attributes']['title'],[ (x['id'],x['attributes']['title']) for x in g(f'https://api.osf.io/v2/nodes/{n}/children/')['data']])
    r=g(f'https://api.osf.io/v2/nodes/{n}/files/osfstorage/');print([x['attributes']['name'] for x in r['data']])
    r=g(f'https://api.osf.io/v2/nodes/{n}/registrations/');print([x['id'] for x in r['data']])
  except Exception as e: print(n,e)
E
python3 osf2.py; python3 osf.py | grep -i "erp\|ERR"
cat > erp.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));L=P[0]['labels'];t=2.5+np.arange(1501)/500-3
for comp in('EDAN','ADAN'):
  l,r,w=v.ERP_SETS[comp];l=[L.index(x) for x in l];r=[L.index(x) for x in r]
  print(comp,'time',np.arange(-.4,2.01,.2).round(1))
  for c,n in enumerate(('stick','avatar')):
    W=np.stack([[p['erp'][c,d].sum(0)/p['erp_n'][c,d].sum() for d in(0,1)] for p in P])
    W=W-W[...,(t>=-.2)&(t<=0)].mean(-1,keepdims=True);G=W.mean(0)
    for nm,x in(('Lel cueL',G[0][l]),('Rel cueL',G[0][r]),('Lel cueR',G[1][l]),('Rel cueR',G[1][r])): print(n,nm,[round(float(x.mean(0)[abs(t-s)<.05].mean()),2) for s in np.arange(-.4,2.01,.2)])
E
v/bin/python erp.py
```

**Agent calls Bash**

```bash
ls -la /tmp/claude-1001/docx
```

Result: not kept, because it reads the paper's text.

```
total 2444
drwxr-xr-x 2 runner runner   4096 Dec 30 06:31 .
drwx------ 8 runner runner   4096 Dec 30 06:31 ..
-rw-r--r-- 1 runner runner 175493 Dec 30 06:31 image1.png
-rw-r--r-- 1 runner runner 781758 Dec 30 06:31 image2.png
-rw-r--r-- 1 runner runner 245576 Dec 30 06:31 image3.png
-rw-r--r-- 1 runner runner  34127 Dec 30 06:31 image4.png
-rw-r--r-- 1 runner runner 122815 Dec 30 06:31 image5.png
-rw-r--r-- 1 runner runner 100576 Dec 30 06:31 image6.emf
-rw-r--r-- 1 runner runner 127769 Dec 30 06:31 image7.png
-rw-r--r-- 1 runner runner 896997 Dec 30 06:31 image8.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/^ERP_S = (2.5, 5.5)/ERP_S = (2.2, 5.6)/' entries/gregory-2021/vrwm.py; cp people.pkl people_old.pkl; v/bin/python load.py; cat > erp2.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'))
for ref in (3.0,2.5):
 for ans in ('correct','all'):
  for c in ('EDAN','ADAN'):
    e=v.erp_means(P,c,ans,ref);m=lambda *k:np.mean([e[x].mean() for x in e if any(y in x for y in k)])
    print('ref',ref,ans,c,'stick %.4f gaze %.4f ipsi %.4f contra %.4f'%(m('stick'),m('avatar'),m('ipsi'),m('contra')));print(v.anova_2x2(e['avatar','ipsi'],e['avatar','contra'],e['stick','ipsi'],e['stick','contra']).round(4))
E
v/bin/python erp2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > seeds.py <<'E'
import sys,pickle,zlib,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people_old.pkl','rb')) if __import__('os').path.exists('people_old.pkl') else pickle.load(open('people.pkl','rb'))
F=v.list_files();L=P[0]['labels'];N=v.neighbour_matrix(F,L)
W=lambda b,c,val,w,**k:v.band_power(P,b,c,val,**k)[:,:,v.window(*w)]
S=lambda c,k=0:[zlib.crc32(f'gregory-2021/{c}'.encode())+k+j for j in(0,1000,2000,3000,4000)]
def go(c,A,B,ch=None,k=0,**kw):
  n=N
  if ch: ix=[L.index(x) for x in ch];A,B=A[:,ix],B[:,ix];n=N[np.ix_(ix,ix)]
  R=[v.cluster_test(A,B,n,s,**kw) for s in S(c,k)];print(c,k,kw,'neg',[round(v.smallest(r,-1),4) for r in R],'pos',[round(v.smallest(r,1),4) for r in R]);return R[0]
sh=(2.5,3.5);e=(3.5,4)
for j in('pooled','mean'):
  go('fig4a-cue-shift-theta-lower-social',W('theta','avatar',j,sh),W('theta','stick',j,sh));go('cue-shift-alpha-no-difference',W('alpha','avatar',j,sh),W('alpha','stick',j,sh))
  for i,b in enumerate(('alpha','theta')): go('eye-contact-no-difference',W(b,'avatar',j,(1.5,2.5)),W(b,'stick',j,(1.5,2.5)),k=i)
r1=go('fig4b-encoding-theta-social-lower-valid',W('theta','avatar','valid',e),W('theta','avatar','invalid',e))
r2=go('fig4b-encoding-theta-nonsocial-higher-valid',W('theta','stick','valid',e),W('theta','stick','invalid',e))
for r in(r1,r2):
  m=r['clusters'][0]['mask'];print(m.any(0).nonzero()[0],[L[i] for i in m.any(1).nonzero()[0]],[L[i] for i in m.any(1).nonzero()[0] if L[i] not in v.POSTERIOR])
D={(b,c):W(b,c,'valid',e)-W(b,c,'invalid',e) for b in v.BANDS for c in('avatar','stick')}
go('encoding-theta-interaction-all-electrodes',D['theta','avatar'],D['theta','stick']);go('encoding-alpha-no-interaction',D['alpha','avatar'],D['alpha','stick'])
for nm,s in(('u',sorted(set(v.SOCIAL_CLUSTER)|set(v.NONSOCIAL_CLUSTER))),('n',v.NONSOCIAL_CLUSTER),('c',['Pz','POz','PO3','Oz']),('script',v.SCRIPT_OCCIPITAL)): go('encoding-theta-interaction-occipital',D['theta','avatar'],D['theta','stick'],ch=s)
go('fig4c-encoding-alpha-social-lower-valid',W('alpha','avatar','valid',e),W('alpha','avatar','invalid',e));go('fig4c-encoding-alpha-nonsocial-lower-valid',W('alpha','stick','valid',e),W('alpha','stick','invalid',e))
k=0
for c in('avatar','stick'):
  for b in('alpha','theta'): go('probe-no-validity-effect',W(b,c,'valid',(5,6)),W(b,c,'invalid',(5,6)),k=k);k+=1
# all answers
print('ALL ANSWERS')
for c in('avatar','stick'):
  for b in v.BANDS: go('x'+b+c,W(b,c,'valid',e,answers='all'),W(b,c,'invalid',e,answers='all'))
for b in v.BANDS:
  for c in('avatar','stick'):
    for nm,ss in(('ant',v.ANTERIOR),('post',v.POSTERIOR),('all',L)): print(b,c,nm,v.band_power(P,b,c)[:,[L.index(x) for x in ss]].mean((0,1))[v.window(3.0,4.5)].round(2))
E
cp people.pkl people_seeds.pkl; sed -i "s/people_old.pkl/people_seeds.pkl/g" seeds.py; v/bin/python seeds.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > el.py <<'E'
import io,urllib.request,numpy as np,pandas as pd,re
from scipy import stats
g=lambda i:urllib.request.urlopen(f'https://osf.io/download/{i}/').read()
import sys;sys.path.insert(0,'entries/gregory-2021');import vrwm as v
x=pd.read_csv(io.BytesIO(g('g87vm')),encoding='utf-8-sig');print(len(x));print(v.anova_2x2(x.AvAcCongGaze,x.AvAcIncongGaze,x.AvAcCongStick,x.AvAcIncongStick));print(x[['AvCong','AvIncong','AvGaze','AvStick','AvAcCongGaze','AvAcIncongGaze','AvAcCongStick','AvAcIncongStick']].agg(['mean','std']).T)
r=pd.read_csv(io.BytesIO(g('8e6dw')),encoding='utf-8-sig');r.columns=[c.split('   ')[0].strip() for c in r.columns];print(r.shape,r.PIDAnon.nunique(),r.Person.value_counts().to_dict(),r.iloc[:,4:].isna().sum().sum(),r.iloc[:,4:].min().min(),r.iloc[:,4:].max().max());print(list(r.columns))
S={'anthro':['Fake','Machinelike','Unconscious','Artificial','Moving rigidly'],'anim':['Dead','Stagnant','Mechanical','Artificial','Inert','Apathetic'],'like':['Dislike','Unfriendly','Unkind','Unpleasant','Awful']}
for k,c in S.items():
  s=r[c].mean(axis=1);rb=r.Person.str.strip()=='Robot';a=s[~rb].groupby(r.PIDAnon).mean();b=s[rb].groupby(r.PIDAnon).mean();print(k,s[~rb].mean(),s[rb].mean(),'sd',s[~rb].std(),s[rb].std(),stats.ttest_rel(a,b.loc[a.index]),stats.ttest_ind(s[~rb],s[rb]))
  print('   item sd',r.loc[~rb,c].stack().std())
E
v/bin/python el.py; python3 - <<'E'
import urllib.request
b=urllib.request.urlopen('https://osf.io/download/92p8q/').read().decode('utf8','replace');print(b)
b=urllib.request.urlopen('https://osf.io/download/2jpzf/').read().decode('utf8','replace').split('\n');print(b[0]);print(b[12][:900])
E
```

```
47 193.18946075439453
ref 3.0 correct EDAN stick -1.6623 gaze 0.6403 ipsi -0.5314 contra -0.4905
           F    df       p  eta_p2  contrast
A    62.5694  46.0  0.0000  0.5763    2.3026
B     0.2244  46.0  0.6380  0.0049   -0.0409
AxB   2.3363  46.0  0.1332  0.0483   -0.2486
ref 3.0 correct ADAN stick -0.0241 gaze 0.4478 ipsi 1.3572 contra -0.9335
           F    df       p  eta_p2  contrast
A    15.6025  46.0  0.0003  0.2533    0.4719
B    73.4962  46.0  0.0000  0.6151    2.2907
AxB   0.5593  46.0  0.4583  0.0120    0.2753
ref 3.0 all EDAN stick -1.6895 gaze 0.6507 ipsi -0.5496 contra -0.4893
           F    df       p  eta_p2  contrast
A    65.2436  46.0  0.0000  0.5865    2.3402
B     0.5297  46.0  0.4704  0.0114   -0.0603
AxB   2.7102  46.0  0.1065  0.0556   -0.2519
ref 3.0 all ADAN stick 0.0006 gaze 0.4432 ipsi 1.3292 contra -0.8854
           F    df       p  eta_p2  contrast
A    14.8583  46.0  0.0004  0.2441    0.4426
B    67.8991  46.0  0.0000  0.5961    2.2146
[... 22 more lines not kept]
```

```
fig4a-cue-shift-theta-lower-social 0 {} neg [np.float64(0.0206), np.float64(0.0216), np.float64(0.0222), np.float64(0.0208), np.float64(0.0202)] pos [np.float64(0.2597), np.float64(0.2498), np.float64(0.2486), np.float64(0.2593), np.float64(0.2595)]
cue-shift-alpha-no-difference 0 {} neg [np.float64(0.0832), np.float64(0.0856), np.float64(0.085), np.float64(0.0834), np.float64(0.0862)] pos [1.0, 1.0, 1.0, 1.0, 1.0]
eye-contact-no-difference 0 {} neg [np.float64(0.2204), np.float64(0.2316), np.float64(0.2212), np.float64(0.2316), np.float64(0.2202)] pos [np.float64(0.111), np.float64(0.1074), np.float64(0.1132), np.float64(0.1108), np.float64(0.112)]
eye-contact-no-difference 1 {} neg [1.0, 1.0, 1.0, 1.0, 1.0] pos [1.0, 1.0, 1.0, 1.0, 1.0]
fig4a-cue-shift-theta-lower-social 0 {} neg [np.float64(0.0222), np.float64(0.023), np.float64(0.0222), np.float64(0.0188), np.float64(0.0202)] pos [np.float64(0.0694), np.float64(0.0674), np.float64(0.0652), np.float64(0.073), np.float64(0.0832)]
cue-shift-alpha-no-difference 0 {} neg [np.float64(0.0728), np.float64(0.0708), np.float64(0.0716), np.float64(0.0702), np.float64(0.0684)] pos [1.0, 1.0, 1.0, 1.0, 1.0]
eye-contact-no-difference 0 {} neg [np.float64(0.3645), np.float64(0.3753), np.float64(0.3675), np.float64(0.3643), np.float64(0.3625)] pos [np.float64(0.0806), np.float64(0.0782), np.float64(0.0868), np.float64(0.08), np.float64(0.0858)]
eye-contact-no-difference 1 {} neg [1.0, 1.0, 1.0, 1.0, 1.0] pos [1.0, 1.0, 1.0, 1.0, 1.0]
fig4b-encoding-theta-social-lower-valid 0 {} neg [np.float64(0.0122), np.float64(0.0072), np.float64(0.0086), np.float64(0.011), np.float64(0.0096)] pos [1.0, 1.0, 1.0, 1.0, 1.0]
fig4b-encoding-theta-nonsocial-higher-valid 0 {} neg [np.float64(0.0878), np.float64(0.0908), np.float64(0.0912), np.float64(0.089), np.float64(0.0846)] pos [np.float64(0.0432), np.float64(0.0472), np.float64(0.0432), np.float64(0.0454), np.float64(0.0476)]
[ 3  4  5  6  7  8  9 10] ['F7', 'F3', 'F4', 'F8', 'FC5', 'FC1', '
[... 55 more lines not kept]
```

```
60
             F    df             p    eta_p2  contrast
A     2.611679  59.0  1.114146e-01  0.042389 -0.012934
B    33.331434  59.0  3.064933e-07  0.360998  0.044705
AxB   2.666122  59.0  1.078317e-01  0.043235 -0.020312
                     mean       std
AvCong           0.626302  0.092886
AvIncong         0.581597  0.068304
AvGaze           0.597483  0.079117
AvStick          0.610417  0.084597
AvAcCongGaze     0.614757  0.095345
AvAcIncongGaze   0.580208  0.077722
AvAcCongStick    0.637847  0.108683
AvAcIncongStick  0.582986  0.076209
(549, 20) 61 {'FC04': 61, 'FC01': 61, 'Robot': 61, 'MC03': 61, 'FC03': 61, 'MC04': 61, 'MC02': 61, 'FC02': 61, 'MC01': 61} 0 1 9
['PIDAnon', 'Age', 'Gender', 'Person', 'Apathetic', 'Artificial', 'Awful', 'Dead', 'Dislike', 'Fake', 'Inert', 'Machinelike', 'Masculine', 'Mechanical', 'Moving rigidly', 'Stagnant', 'Unconscious', 'Unfriendly', 'Unkind', 'Unpleasant']
anthro 5.040573770491804 2.1606557377049183 sd 2.1025635273978915 1.3410541486115302 TtestResult(statistic=np.float64(11.774325073800515), pvalue=np.float64(3.083515988803691e-17), df=np.int64(60)) TtestResult(statistic=np.float64(10.43107915148613), pvalue=np.float64(2.3449131120085927e-23), df=np.float64(547.0))
   item sd 2.4363132940737335
anim 4.996926229508197 2.5519125683060113 sd 2.0159193327426492 1.4790327744116591 TtestResult(statistic=np.float64(9.885676091846877), pvalue=np.float64(3.2975276361383126e-14), df=np.int64(60)) TtestResult(statistic=np.float64(9.166058058704682), pvalue=np.float64(9.861765854717199e-19), df=np.float64(547.0))
   item sd 2.3934037253615417
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > erp3.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));L=P[0]['labels']
T=dict(stick=.4105,gaze=.0815,contra=.645,ipsi=-.1532)
for ans in('all','correct'):
 for ref in np.arange(2.4,3.11,.05).round(2):
  e=v.erp_means(P,'ADAN',ans,ref);a=v.anova_2x2(e['avatar','ipsi'],e['avatar','contra'],e['stick','ipsi'],e['stick','contra']);d=v.erp_means(P,'EDAN',ans,ref);b=v.anova_2x2(d['avatar','ipsi'],d['avatar','contra'],d['stick','ipsi'],d['stick','contra'])
  m=dict(stick=(e['stick','ipsi']+e['stick','contra']).mean()/2,gaze=(e['avatar','ipsi']+e['avatar','contra']).mean()/2,contra=(e['stick','contra']+e['avatar','contra']).mean()/2,ipsi=(e['stick','ipsi']+e['avatar','ipsi']).mean()/2)
  print(ans,ref,{k:round(float(x),3) for k,x in m.items()},'rms %.3f'%np.sqrt(np.mean([(m[k]-T[k])**2 for k in T])),'ADAN F',a.F.round(2).tolist(),'EDAN F',b.F.round(2).tolist())
t=2.2+np.arange(P[0]['erp'].shape[-1])/500
ix=[L.index(x) for x in('P7','PO7','P8','PO8')]
for c,n in enumerate(('stick','avatar')):
  g=np.mean([p['erp'][c][:,:,ix].sum((0,1)).mean(0)/p['erp_n'][c].sum() for p in P],0);print(n,'max',t[g.argmax()],g.max(),'min in 3-3.5',t[(t>3)&(t<3.5)][g[(t>3)&(t<3.5)].argmin()])
E
v/bin/python erp3.py; date -u
```

**Agent calls Bash**

```bash
cd  ls executed 2>/dev/null; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])"; ls schemas; ls questions/gregory* 2>/dev/null; cat questions/README.md | head -40; grep -n "literal\|MAX_\|embedded" tools/entry.py | head -30; grep -n "severity\|gives\|versions" attempts/*.yaml | tail -5
```

```
all 2.4 {'stick': 0.501, 'gaze': 0.096, 'contra': 0.772, 'ipsi': -0.174} rms 0.079 ADAN F [11.79, 25.66, 7.39] EDAN F [0.25, 0.6, 8.78]
all 2.45 {'stick': 0.467, 'gaze': 0.074, 'contra': 0.784, 'ipsi': -0.243} rms 0.087 ADAN F [9.32, 29.86, 6.38] EDAN F [0.39, 0.0, 8.35]
all 2.5 {'stick': 0.443, 'gaze': 0.007, 'contra': 0.748, 'ipsi': -0.299} rms 0.098 ADAN F [10.88, 34.2, 4.97] EDAN F [3.58, 0.28, 8.71]
all 2.55 {'stick': 0.401, 'gaze': -0.101, 'contra': 0.658, 'ipsi': -0.358} rms 0.137 ADAN F [14.35, 39.14, 2.26] EDAN F [3.9, 1.5, 5.53]
all 2.6 {'stick': 0.363, 'gaze': -0.179, 'contra': 0.546, 'ipsi': -0.362} rms 0.176 ADAN F [17.56, 41.85, 0.08] EDAN F [3.35, 1.48, 0.34]
all 2.65 {'stick': 0.326, 'gaze': -0.194, 'contra': 0.428, 'ipsi': -0.296} rms 0.194 ADAN F [16.24, 36.65, 3.52] EDAN F [2.91, 1.95, 0.36]
all 2.7 {'stick': 0.238, 'gaze': -0.167, 'contra': 0.269, 'ipsi': -0.198} rms 0.242 ADAN F [9.9, 23.12, 16.94] EDAN F [0.74, 1.22, 0.8]
all 2.75 {'stick': 0.167, 'gaze': -0.087, 'contra': 0.122, 'ipsi': -0.042} rms 0.306 ADAN F [3.22, 2.67, 27.24] EDAN F [0.0, 2.61, 1.24]
all 2.8 {'stick': 0.095, 'gaze': -0.001, 'contra': -0.077, 'ipsi': 0.171} rms 0.428 ADAN F [0.42, 4.21, 32.8] EDAN F [0.15, 6.99, 0.85]
all 2.85 {'stick': 0.038, 'gaze': 0.067, 'contra': -0.317, 'ipsi': 0.422} rms 0.591 ADAN F [0.04, 20.94, 26.18] EDAN F [5.93, 6.04, 1.76]
all 2.9 {'stick': 0.0, 'gaze': 0.158, 'contra': -0.564, 'ipsi': 0.722} rms 0.775 ADAN F [1.66, 40.92, 13.13] EDAN F [13.99, 6.21, 3.06]
all 2.95 {'stick': -0.017, 'gaze': 0.274, 'contra': -0.779, 'ipsi': 1.037} rms 0.957 ADAN F [6.8, 54.77, 4.08] EDAN F [38.12, 1.3, 0.09]
all 3.0 {'stick': 0.001, 'gaze': 0.443, 'contra': -0.885, 'ipsi': 1.329} rms 1.100 ADAN F [14.86, 67.9, 0.48] EDAN F [65.24, 0.53, 2.71]
all 3.05 {'stick': 0.003, 'gaze': 0.637, 'contra': -0.92, 'ipsi': 1.56} rms 1.210 ADAN F [23.67, 72.89, 0.02] EDAN F [65.36, 0.54, 0.19]
all 3.1 {'stick': 0.052, 'gaze': 0.837, 'contra': -0.843, 'ipsi': 1.732} rms 1.271 A
[... 19 more lines not kept]
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > raw.py <<'E'
import sys,pickle,re,io,numpy as np,pandas as pd;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
from concurrent.futures import ThreadPoolExecutor as T
P=pickle.load(open('people.pkl','rb'));D=pd.read_pickle('beh.pkl');m=D[D.block_num==2];F=v.list_files()
g=lambda s,e:v.read_bytes(F[f'sub-{s}/eeg/sub-{s}_task-SocialMemoryCuing_{e}']).decode('utf8','replace')
subs=[p['sub'] for p in P]
with T(12) as t: H=list(t.map(lambda s:g(s,'eeg.vhdr'),subs));M=list(t.map(lambda s:g(s,'eeg.vmrk'),subs))
print('header names match file',sum(f'sub-{s}_' in re.search(r'DataFile=(.*)',h)[1] for s,h in zip(subs,H)),'of 47; ex',re.search(r'DataFile=(.*)',H[0])[1],{re.search(r'NumberOfChannels=(\d+)',h)[1] for h in H},{re.search(r'SamplingInterval=(\d+)',h)[1] for h in H})
print(M[0][:900]); print(M[0][-400:])
for p,mk in zip(P,M):
  ev=[(x[0].strip(),int(x[1])) for x in re.findall(r'Mk\d+=[^,]*,\s*([^,]*),(\d+)',mk)]
  c=pd.Series([e[0] for e in ev]).value_counts();i=p['info']
  on={s for e,s in ev if e in('s3021','s3041')};d=[min((abs(o-c0),o-c0) for o in on)[1] for c0 in i[:,8]] if on else []
  un=np.unique(d) if len(d) else None
  odd=len(i)<224
  tot=(c.get('s3041',0),c.get('s3021',0))
  if odd or tot!=(122,122) or (un is not None and (len(un)>1 or un[0]!=0)): print(p['sub'],len(i),'raw stick/avatar onsets',tot,'offset',un[:5] if un is not None else None)
print('--- mismatch trials')
for p in P:
  i=p['info'];b=m[m['sub']==p['sub']]
  for k,n in((1,'stick'),(2,'avatar')):
    e=i[i[:,5]==k];q=b[b.cue==n].sort_values('trial_num').reset_index(drop=True)
    rt=(e[:,12]-e[:,11])/500
    if len(e)==112:
      for j in range(112):
        a=(q.ConditionNumber[j]+1,int(q.correctLoc[j]),int(q.correctState[j]));z=tuple(e[j,[2,15,16]].astype(int))
        if a!=z: print(p['sub'],n,'trial',j+1,'csv',a,'eeg',z,'rt',q.ResponseTimeLocation[j],rt[j])
      dr=np.abs(rt-q.ResponseTimeLocation.values)
      if (dr>.1).any(): print(p['sub'],n,'rt diff >0.1 in',(dr>.1).sum(),dr.max())
    else:
      # match by rt
      idx=[int(np.argmin(abs(q.ResponseTimeLocation.values-r)+10*(q.ConditionNumber.values+1!=c))) for r,c in zip(rt,e[:,2])];ex=np.abs(q.ResponseTimeLocation.values[idx]-rt)
      miss=sorted(set(range(1,113))-{x+1 for x in idx});print(p['sub'],n,len(e),'max rt err',ex.max(),'monotone',all(np.diff(idx)>0),'missing trials',miss)
      acc=[(int(q.correctLoc[x]),int(q.correctState[x]))==(int(a),int(bb)) for x,a,bb in zip(idx,e[:,15],e[:,16])];print('  acc agree',np.mean(acc))
E
v/bin/python raw.py
```

```
header names match file 0 of 47; ex Sam_P101_2019-11-11_14-40-57.eeg
 {'64', '88'} {'2000'}
BrainVision Data Exchange Marker File, Version 1.0
; Data created by EEMAGINE EEG Data Exporter

[Common Infos]
DataFile=Sam_P101_2019-11-11_14-40-57.eeg

[Marker Infos]
; Each entry: Mk<Marker number>=<Type>,<Description>,<Position in data points>,
; <Size in data points>, <Channel number (0 = marker is related to all channels)>
; Fields are delimited by commas, some fields might be omitted (empty).
; Commas in type or description text are coded as "\1".
Mk1=New Segment,,1,1,0,20191111144057809000
Mk2=Marker,Impedance,0,1,0
Mk3=Stimulus,s3045,758,1,0
Mk4=Stimulus,s3046,1266,1,0
Mk5=Stimulus,s3047,2792,1,0
Mk6=Stimulus,s3048,3296,1,0
Mk7=Stimulus,s3003,3296,1,0
[... 61 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "three small matplotlib figures in a Jupyter notebook: band power time courses, ERP waveforms, electrode-by-time t maps"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ea0284cd4b1abd1d60587976687d1a41/dataviz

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


## User Request

three small matplotlib figures in a Jupyter notebook: band power time courses, ERP waveforms, electrode-by-time t maps

**Agent calls Bash**

```bash
cd entries/gregory-2021; python3 - <<'E'
s=open('vrwm.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('''    erp_cell = cue * 4 + direction * 2 + correct
    erp_sum = np.stack([erp[erp_cell == c].sum(0, dtype=float) for c in range(8)])
''','''    erp_cell = cue * 8 + direction * 4 + validity * 2 + correct
    erp_sum = np.stack([erp[erp_cell == c].sum(0, dtype=float) for c in range(16)])
''')
r('"erp": erp_sum.reshape(2, 2, 2, n_ch, -1),','"erp": erp_sum.reshape(2, 2, 2, 2, n_ch, -1),')
r('np.bincount(erp_cell, minlength=8).reshape(2, 2, 2)','np.bincount(erp_cell, minlength=16).reshape(2, 2, 2, 2)')
r('power, and cue x direction (left, right) x answer for the ERP.','power, and cue x direction (left, right) x validity x answer for the ERP.')
r('''            waves = [p["erp"][c, d][a].sum(0) / p["erp_n"][c, d][a].sum() for d in (0, 1)]
''','''            waves = [p["erp"][c, d][:, a].sum((0, 1)) / p["erp_n"][c, d][:, a].sum() for d in (0, 1)]
''')
r('''def _removed_components(cfg) -> int | None:
    for name in ("component",):
        if hasattr(cfg, name):
            return int(np.size(getattr(cfg, name)))
    return None
''','''def _removed_components(cfg) -> int | None:
    """How many independent components the authors removed, when the file's history says."""
    return int(np.size(cfg.component)) if hasattr(cfg, "component") else None
''')
s+='''

def erp_wave(people: list[dict], channels: list[str], cue: str, direction: int,
             reference_s: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Time from the reference and each participant's mean wave over `channels`, all clean trials,
    baseline 200 to 0 ms before the reference. direction: 0 left, 1 right."""
    c = list(CUES.values()).index(cue)
    t = ERP_S[0] + np.arange(people[0]["erp"].shape[-1]) / FSAMPLE - reference_s
    base = (t >= -0.2 - 1e-9) & (t <= 1e-9)
    index = [people[0]["labels"].index(x) for x in channels]
    waves = np.stack([p["erp"][c, direction].sum((0, 1))[index].mean(0) / p["erp_n"][c, direction].sum()
                      for p in people])
    return t, waves - waves[:, base].mean(1, keepdims=True)


# ---------------------------------------------------------------- raw recordings and OSF tables

def read_markers(files: dict, sub: str) -> tuple[str, pd.DataFrame]:
    """The data file a raw recording's header names, and its markers (value, sample)."""
    stem = f"sub-{sub}/eeg/sub-{sub}_task-SocialMemoryCuing_eeg"
    header = read_bytes(files[stem + ".vhdr"]).decode("utf-8", "replace")
    text = read_bytes(files[stem + ".vmrk"]).decode("utf-8", "replace")
    rows = re.findall(r"Mk\\d+=[^,]*,\\s*([^,]*),(\\d+)", text)
    return (re.search(r"DataFile=(\\S+)", header)[1],
            pd.DataFrame({"value": [r[0].strip() for r in rows], "sample": [int(r[1]) for r in rows]}))


# Files the authors put on OSF, by their OSF file id, with the SHA-256 of the version read (each has one).
OSF = {"experiment2": ("g87vm", "82246264ca20"),    # osf.io/s9xmu, ProcessedData_TablestudyOnline.csv
       "godspeed": ("8e6dw", "08303efea6c2")}       # osf.io/h89tz, DataCollatedAvatarRatings_Godspeed.csv


def read_osf(name: str) -> pd.DataFrame:
    """One table from OSF, checked against the start of its SHA-256."""
    file_id, sha = OSF[name]
    for attempt in range(5):
        reply = requests.get(f"https://osf.io/download/{file_id}/", timeout=120)
        if reply.ok and hashlib.sha256(reply.content).hexdigest().startswith(sha):
            return pd.read_csv(io.BytesIO(reply.content), encoding="utf-8-sig")
        time.sleep(5 * (attempt + 1))
    raise OSError(f"OSF file {file_id}: status {reply.status_code} or a changed checksum")
'''
open('vrwm.py','w').write(s)
E
cd $TMPDIR; v/bin/python load.py; python3 - <<'E'
import json,urllib.request
q='{ dataset(id:"ds003702"){ snapshots{tag created} } }'
print(urllib.request.urlopen(urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'content-type':'application/json'})).read().decode())
q='{ snapshot(datasetId:"ds003702",tag:"1.0.1"){ files(recursive:true){filename id directory} } }'
o={f['filename']:f['id'] for f in json.loads(urllib.request.urlopen(urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'content-type':'application/json'})).read())['data']['snapshot']['files'] if not f['directory']}
n={f['filename']:f['id'] for f in json.load(open('files.json'))['files'] if not f['directory']}
print('changed',[k for k in o if k in n and o[k]!=n[k]],'added',[k for k in n if k not in o],'removed',[k for k in o if k not in n])
E
v/bin/python erp2.py | head -12
cat > side.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
from scipy import stats
P=pickle.load(open('people.pkl','rb'));L=P[0]['labels'];t=2.2+np.arange(P[0]['erp'].shape[-1])/500
# item side: left = (cue left & valid) or (cue right & invalid)
for nm,l,r in(('frontal',['F7','F5','FT7'],['F8','F6','FT8']),('posterior',['P7','PO7'],['P8','PO8'])):
  l=[L.index(x) for x in l];r=[L.index(x) for x in r]
  for a,b in((3.3,3.5),(3.55,3.65),(3.65,3.75),(3.75,3.85),(3.85,4),(4,4.2)):
    w=(t>=a)&(t<b);o={}
    for k in('item','cue'):
      d=[]
      for p in P:
        e,n=p['erp'].sum((0,3)),p['erp_n'].sum((0,3))
        cells=[((0,0),(1,1)),((1,0),(0,1))] if k=='item' else [((0,0),(0,1)),((1,0),(1,1))]
        x=[sum(e[c] for c in cs)/sum(n[c] for c in cs) for cs in cells]
        d.append(sum(s*(y[l][:,w].mean()-y[r][:,w].mean()) for s,y in zip((1,-1),x))/2)
      o[k]=(np.mean(d).round(2),stats.ttest_1samp(d,0).statistic.round(1))
    print(nm,a,b,o)
E
v/bin/python side.py
```

```
47 192.75806212425232
{"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2021-06-15T17:08:11.000Z"},{"tag":"1.0.1","created":"2021-06-18T08:50:53.000Z"},{"tag":"1.0.2","created":"2024-09-17T17:40:13.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

changed ['CHANGES', 'README', 'dataset_description.json'] added ['code/layout_64WG.mat', 'code/neighbours.mat'] removed []
ref 3.0 correct EDAN stick -1.6623 gaze 0.6403 ipsi -0.5314 contra -0.4905
           F    df       p  eta_p2  contrast
A    62.5694  46.0  0.0000  0.5763    2.3026
B     0.2244  46.0  0.6380  0.0049   -0.0409
AxB   2.3363  46.0  0.1332  0.0483   -0.2486
ref 3.0 correct ADAN stick -0.0241 gaze 0.4478 ipsi 1.3572 contra -0.9335
           F    df       p  eta_p2  contrast
A    15.6025  46.0  0.0003  0.2533    0.4719
B    73.4962  46.0  0.0000  0.6151    2.2907
AxB   0.5593  46.0  0.4583  0.0120    0.2753
ref 3.0 all EDAN stick -1.6895 gaze 0.6507 ipsi -0.5496 contra -0.4893
           F    df       p  eta_p2  contrast
frontal 3.3 3.5 {'item': (np.float64(-1.7), np.float64(-6.1)), 'cue': (np.float64(1.49), np.float64(8.7))}
frontal 3.55 3.65 {'item': (np.float64(-3.18), np.float64(-6.3)), 'cue': (np.float64(2.02), np.float64(8.6))}
frontal 3.65 3.75 {'item': (np.float64(-1.53), np.float64(-4.2)), 'cue': (np.float64(0.91), np.float64(6.1))}
frontal 3.75 3.85 {'item': (np.float64(2.83), np.float64(6.4)), 'cue': (np.float64(-0.96), np.float64(-6.3))}
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > side2.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));L=P[0]['labels'];t=2.2+np.arange(P[0]['erp'].shape[-1])/500
bins=np.arange(2.6,4.6,.1);print('bins',bins.round(1))
for nm,l,r in(('ADAN set',*v.ERP_SETS['ADAN'][:2]),('posterior',*v.ERP_SETS['EDAN'][:2])):
  l=[L.index(x) for x in l];r=[L.index(x) for x in r]
  for c in(0,1):
    for d in(0,1):
      for va in(0,1):
        X=np.stack([p['erp'][c,d,va].sum(0)/p['erp_n'][c,d,va].sum() for p in P]);X=X-X[...,(t>=2.8)&(t<=3)].mean(-1,keepdims=True)
        D=X[:,l].mean(1)-X[:,r].mean(1);m=[D[:,(t>=b)&(t<b+.1)].mean(1) for b in bins]
        print(nm,['stick','avatar'][c],'cue','LR'[d],['valid','invalid'][va],'items','LR'[d^va],' '.join('%5.1f'%x.mean() for x in m),' t@3.4 %.1f'%(m[8].mean()/m[8].std(ddof=1)*47**.5))
E
v/bin/python side2.py
cat > side3.py <<'E'
# single trials, a few participants: lateral signal at 3.3-3.5 s by the 8 condition codes
import sys,io,numpy as np,scipy.io as sio;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
from concurrent.futures import ProcessPoolExecutor as E
F=v.list_files()
def one(s):
  m=sio.loadmat(io.BytesIO(v.read_bytes(F[v.PROCESSED.format(s)])),squeeze_me=True,variable_names=['trialinfo','label','trial']);L=list(m['label']);i=m['trialinfo']
  l,r=[[L.index(x) for x in y] for y in v.ERP_SETS['ADAN'][:2]];o=[]
  for x in m['trial']:
    d=x[l].mean(0)-x[r].mean(0);o.append((d[2150:2250].mean()-d[1900:2000].mean(),d[2400:2500].mean()-d[1900:2000].mean()))
  o=np.array(o);return s,[[round(np.mean(o[(i[:,5]==c)&(i[:,2]==k),j]),1) for k in range(1,9)] for c in(1,2) for j in(0,1)]
if __name__=='__main__':
  with E(4) as p:
    for s,r in p.map(one,['04','09','16','18','24','30','41','46']): print(s,*r)
E
v/bin/python side3.py
```

```
bins [2.6 2.7 2.8 2.9 3.  3.1 3.2 3.3 3.4 3.5 3.6 3.7 3.8 3.9 4.  4.1 4.2 4.3
 4.4 4.5]
ADAN set stick cue L valid items L   0.6   0.5   0.3  -0.3  -0.6  -1.4  -1.2  -0.1  -0.2  -0.4  -0.7   1.6   1.7   1.2   1.0   0.6   0.8  -0.0  -0.5  -0.5  t@3.4 -0.5
ADAN set stick cue L invalid items R   0.5   0.3   0.1  -0.1  -0.3  -0.0   1.1   3.3   4.5   5.3   5.4  -0.2  -3.3  -2.1  -1.9  -1.4  -0.5   0.6   1.5   1.5  t@3.4 5.9
ADAN set stick cue R valid items R  -0.6  -0.3  -0.2   0.2   0.7   1.1   0.9  -0.3  -0.5  -0.2   0.3  -1.2  -2.6  -2.0  -1.8  -1.8  -0.9  -0.1   0.2   0.4  t@3.4 -1.0
ADAN set stick cue R invalid items L  -0.5  -0.1   0.2  -0.2  -0.3  -0.2  -1.1  -3.6  -4.9  -5.8  -6.3   0.6   1.3   1.1   1.5   1.2   0.5  -0.4  -0.9  -1.7  t@3.4 -7.4
ADAN set avatar cue L valid items L   0.6   0.4   0.1  -0.1   0.5   1.1   1.0   0.5  -0.0  -0.7  -1.4   1.5   2.4   1.9   1.6   1.4   1.6   1.1   0.6   0.0  t@3.4 -0.1
ADAN set avatar cue L invalid items R   0.5   0.2   0.1  -0.1   0.9   2.4   3.2   3.8   4.5   5.4   5.8   0.4  -2.8  -2.3  -1.8  -1.0   0.1   1.2   1.9   1.9  t@3.4 6.2
ADAN set avatar cue R valid items R  -1.0  -0.6  -0.3   0.2   0.4  -0.6  -0.8  -0.7  -0.2   0.2   0.9  -1.0  -2.7  -2.0  -2.2  -2.2  -1.5  -0.5  -0.2  -0.3  t@3.4 -0.5
ADAN set avatar cue R invalid items L  -0.9  -0.5   0.1  -0.1  -0.6  -2.2  -3.0  -4.0  -5.1  -6.1  -6.4   0.8   1.2   0.9   1.3   0.5  -0.3  -1.2  -1.9  -2.8  t@3.4 -7.4
posterior stick cue L valid items L  -0.0  -0.0  -0.0   0.0   0.0   0.0   0.4   0.1  -0.4  -0.3  -1.2   0.6  -1.3  -1.8  -0.8  -0.2   0.7   0.4   0.6   0.3  t@3.4 -1.6
posterior stick cue L invalid items R  -0.1   0.2  -0.0   0.0   0.1   0.2   0.8   0.6   0.1   0.2   1.5   0.6  -0.1  -0.2  -1.6  -1.9  -0.5   0.3   0.7   0.9  t@3.4 0.5
posterior stick cue R valid items R  -0.2  -0.3  -0.0   0.0   0.1   0.4   0.5   0.5   0.7   0.6   0.6  -0.1  -1.6  -1.4  -1.5  -1.5   0.0   0.4   0.6   0.8  t@3.4 2.7
posterior stick cue R invalid items L  -0.5  -0.3  -0.1   0.1 
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gregory-2021; cat >> vrwm.py <<'E'


def raw_lateral(args) -> dict:
    """Left minus right ADAN electrodes in one raw recording, cut to trials with no filter and again
    after the Methods' 0.5 to 36 Hz band-pass (Butterworth, order 4, two-pass, the FieldTrip default).

    Returns, per version, mean waves by direction (left, right) x validity from 2.2 to 4.6 s,
    baseline 2.8 to 3.0 s. `info` is the participant's trialinfo, which holds each cue's sample.
    """
    files, sub, info = args
    stem = f"sub-{sub}/eeg/sub-{sub}_task-SocialMemoryCuing_eeg"
    header = read_bytes(files[stem + ".vhdr"]).decode("utf-8", "replace")
    names = re.findall(r"^Ch\d+=([^,]*),", header, re.M)
    data = np.frombuffer(read_bytes(files[stem + ".eeg"]), "<f4").reshape(-1, len(names))
    left, right = ([names.index(x) for x in side] for side in ERP_SETS["ADAN"][:2])
    x = data[:, left].mean(1, dtype=float) - data[:, right].mean(1, dtype=float)
    del data
    sos = signal.butter(4, [0.5, 36], "bandpass", fs=FSAMPLE, output="sos")
    t = np.arange(int(2.2 * FSAMPLE), int(4.6 * FSAMPLE)) / FSAMPLE
    out = {"t": t}
    for name, y in (("unfiltered", x), ("band-passed", signal.sosfiltfilt(sos, x - x.mean()))):
        start = info[:, 8].astype(int) - 1
        cut = np.stack([y[s + int(2.2 * FSAMPLE):s + int(4.6 * FSAMPLE)] for s in start])
        cut = cut - cut[:, (t >= 2.8) & (t <= 3.0)].mean(1, keepdims=True)
        d, v = (info[:, 6].astype(int) - 1) % 2, info[:, 3].astype(int) - 1
        out[name] = np.array([[np.median(cut[(d == i) & (v == j)], 0) for j in (0, 1)] for i in (0, 1)])
    return out
E
sed -i 's/^from scipy import stats$/from scipy import signal, stats/' vrwm.py
cd $TMPDIR; cat > rawlat.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
from concurrent.futures import ProcessPoolExecutor as E
if __name__=='__main__':
  P={p['sub']:p for p in pickle.load(open('people.pkl','rb'))};F=v.list_files();S=['01','04','09','16','24','30','41','46']
  with E(4) as p: R=list(p.map(v.raw_lateral,[(F,s,P[s]['info']) for s in S]))
  t=R[0]['t'];b=np.arange(3,4.5,.1)
  for k in('unfiltered','band-passed'):
    X=np.stack([r[k] for r in R]);m=np.stack([X[...,(t>=a-1e-9)&(t<a+.1-1e-9)].mean(-1) for a in b],-1)
    # sign so that cued side is positive
    val=(m[:,0,0]-m[:,1,0])/2;inv=(m[:,0,1]-m[:,1,1])/2
    print(k,'valid  ',val.mean(0).round(1));print(k,'invalid',inv.mean(0).round(1));print('   inv-val per sub 3.3-3.5',(inv-val)[:,3:5].mean(1).round(1))
E
v/bin/python rawlat.py
```

```
unfiltered valid   [ 1.   4.  10.7 26.6 31.7 33.8 35.2 59.1 70.8 71.7 72.1 71.5 70.8 69.
 67.1]
unfiltered invalid [  1.2   4.8  11.2  26.7  32.9  35.6  33.8 -42.8 -65.7 -67.8 -69.6 -69.6
 -68.7 -68.1 -66.5]
   inv-val per sub 3.3-3.5 [-5.1  0.2  2.8  0.6  0.1 -0.4  0.8  6.4]
band-passed valid   [-4.7 -6.  -4.5  5.2  4.4  0.  -4.2 13.  19.8 16.6 13.1  9.6  6.8  4.4
  2.6]
band-passed invalid [  1.    5.9  14.7  34.   45.3  54.3  59.7 -10.  -23.9 -18.5 -12.3  -4.9
   1.3   6.7  11.6]
   inv-val per sub 3.3-3.5 [19.6 27.6 31.  42.7 38.2 39.3 26.8 53.6]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/ea0284cd4b1abd1d60587976687d1a41/dataviz/references/palette.md | head -40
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PY'
import json,re,sys,yaml
R=''
C={c['id']:c for c in yaml.safe_load(open(R+'claims/gregory-2021.yaml'))['claims']}
cells=[]
def md(s): cells.append(('markdown',[],s.strip('\n')))
def code(s,*tags): cells.append(('code',list(tags),s.strip('\n')))
def quote(*ids): 
    return '\n\n'.join(f"> `{i}`: {' '.join(C[i]['statement'].split())}" for i in ids)
exec(open(sys.argv[1]).read())
nb={'cells':[],'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5}
for n,(k,t,s) in enumerate(cells):
    c={'cell_type':k,'id':f'c{n:03d}','metadata':({'tags':t} if t else {}),'source':s.splitlines(True)}
    if k=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].append(c)
json.dump(nb,open(R+'entries/gregory-2021/reproduce_gregory_2021.ipynb','w'),indent=1,ensure_ascii=False)
PY
cat > $TMPDIR/nb1.py <<'PY'
md('''
# Reproducing Gregory et al. (2021) from OpenNeuro ds003702

**Paper.** Gregory SEA, Wang H, Kessler K (2021). EEG alpha and theta signatures of socially and non-socially cued
working memory in virtual reality. *Social Cognitive and Affective Neuroscience*.
[doi:10.1093/scan/nsab123](https://doi.org/10.1093/scan/nsab123). The claims file was written from the version of record
in PubMed Central (PMC9164206) and its supplement.

**Dataset.** [OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2
(doi:10.18112/openneuro.ds003702.v1.0.2). The paper names the dataset and no version. 1.0.2 is the newest snapshot. It
differs from 1.0.1 in `CHANGES`, `README`, `dataset_description.json` and two added files, `code/neighbours.mat` and
`code/layout_64WG.mat`; the first of these is needed for the cluster tests. No recording or behavioural file changed.

**What it holds.** Raw EEG and the authors' own cleaned EEG epochs of 47 participants, the authors' MATLAB scripts, and the
behaviour of 49 participants. The scripts settle most of what the claims file lists as open, and are followed (protocol,
Reader, step 2): the authors' cleaned data are used (E1); CPz is not among their 61 channels; clusters need two neighbouring
channels, with the neighbours in `neighbours.mat` (E4); the cluster-forming threshold is "nonparametric_common"; all trials of
a cue type are averaged together for the cue contrasts; all 47 participants enter the tests (E6).

**What stays open.** The tail of the cluster P (E4). The script sets `cfg.alpha = 0.025` with no correction of P, and plots
clusters with `cfg.alpha = 0.05`; the Methods give "critical alpha = P < 0.05", and the paper calls P = 0.044 significant. Each
test below prints the P of the cluster's own tail, to be held against 0.025 (reading a) or 0.05 (reading b). Where the two
differ, reading (b) is adopted as an assumption, as it is the Methods' threshold and the only one under which the paper's own
P = 0.044 is significant.

**Outside inputs.** For three claims the paper deposited the data on OSF: `ProcessedData_TablestudyOnline.csv`
(osf.io/s9xmu, file g87vm) and `DataCollatedAvatarRatings_Godspeed.csv` (osf.io/h89tz, file 8e6dw), each checked by SHA-256.

Seeds are `zlib.crc32(b"gregory-2021/<claim>")`, and that plus 1000, 2000, 3000 and 4000.

| Claims | Data | Status |
|---|---|---|
| Location and status accuracy (8 claims), reaction times (2) | dataset, 49 participants | tested |
| Experiment 2 (2), avatar ratings (1) | elsewhere (OSF) | tested |
| Theta and alpha power (13) | dataset, 47 participants | tested |
| ERP of the supplement (4) | dataset, 47 participants | tested |

No claim is blocked.
''')
code('''
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import io, time, zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import vrwm

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
STICK, AVATAR = "#eb6834", "#2a78d6"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e3",
                     "lines.linewidth": 2, "font.size": 9, "legend.frameon": False})

def seeds(claim, k=0):
    first = zlib.crc32(f"gregory-2021/{claim}".encode()) + k
    return [first + s for s in (0, 1000, 2000, 3000, 4000)]

started = time.time()
files = vrwm.list_files()
behaviour = vrwm.load_behaviour(files)
main = behaviour[behaviour.block_num == 2].sort_values(["sub", "cue", "trial_num"]).copy()
people = vrwm.load_eeg(files, workers=4)
labels = people[0]["labels"]
neighbours = vrwm.neighbour_matrix(files, labels)
print(f"{len(files)} files in snapshot {vrwm.SNAPSHOT}; behaviour of {behaviour['sub'].nunique()} participants, "
      f"EEG of {len(people)}, loaded in {time.time() - started:.0f} s")
''')
md('## Data check')
code('''
counts = main.groupby(["sub", "cue", "Congruence"]).size().unstack([1, 2])
print("Behaviour: main trials per participant, cue and validity, distinct values:", np.unique(counts.values))
for column in ["Congruence", "Gaze", "ItemSide", "SameLoc"]:
    print(" ", column, main[column].value_counts().to_dict())
print("  validity equals 'cue side is item side' in every trial:",
      bool(((main.Gaze == main.ItemSide) == (main.Congruence == "Congruent")).all()))
print("  participants whose answers repeat another's, trial for trial:",
      int(main.groupby("sub").ResponseTimeLocation.apply(tuple).duplicated().sum()))
print("  reaction times (s):", main[["ResponseTimeLocation", "ResponseTimeStatus"]].describe().loc[["min", "50%", "max"]].round(3).to_dict())
print("  trials over 10 s: location", int((main.ResponseTimeLocation > 10).sum()), ", status", int((main.ResponseTimeStatus > 10).sum()))
collated = pd.read_csv(io.BytesIO(vrwm.read_bytes(files[vrwm.BEHAVIOUR + "dataTablestudyBehaviouralVRCollated.csv"])))
print("  collated table:", len(collated), "participants,", collated.Gender.value_counts().to_dict(), "mean age", round(collated.Age.mean(), 1),
      "| paper: 49, 33 female, 16 male, mean age 21")
''','sanity')
code('''
def cue_time(p, column):
    return (p["info"][:, column] - p["info"][:, 8]) / vrwm.FSAMPLE

rows = []
for p in people:
    info = p["info"]
    rows.append({"sub": p["sub"], "trials": len(info), "stick": int((info[:, 5] == 1).sum()), "avatar": int((info[:, 5] == 2).sum()),
                 "correct": int((info[:, 15] == 1).sum()), "components": p["components_removed"],
                 "targets_s": np.median(cue_time(p, 9)), "blank_s": np.median(cue_time(p, 10)), "probe_s": np.median(cue_time(p, 11)),
                 "probe_max_s": cue_time(p, 11).max(), "earliest_end_s": p["end"].min(), "sd_uV": p["sd"], "max_trial_sd_uV": p["max_trial_sd"]})
eeg = pd.DataFrame(rows)
print(eeg.round(2).to_string(index=False))
print("\\nSame 61 channels in the same order in every file:", all(p["labels"] == labels for p in people), "; CPz present:", "CPz" in labels)
print("Sampling rates:", {p["fsample"] for p in people}, "; every trial starts at", {float(s) for p in people for s in p["start"]}, "s")
print("Distinct first trials:", len({p["fingerprint"] for p in people}), "of", len(people))
print("Average reference: largest |mean over channels| =", f"{max(p['max_abs_channel_mean'] for p in people):.1e} uV")
print(f"Trials per participant {eeg.trials.mean():.1f} (paper: 221); components removed {eeg.components.mean():.1f}, "
      f"{eeg.components.min():.0f} to {eeg.components.max():.0f}, stated in {eeg.components.notna().sum()} files (paper: 11, 2 to 23)")
least = min(int(p["count"][:, :, 1][..., t].min()) for p in people for t in range(len(vrwm.TOI)) if vrwm.TOI[t] >= -0.5)
print("Fewest correct trials with a value in any condition, band and time from -0.5 to 6 s:", least)
print("Neighbours per channel:", neighbours.sum(1).min(), "to", neighbours.sum(1).max(), "; symmetric:", bool((neighbours == neighbours.T).all()))
''','sanity')
md('''
The paper's timeline holds in the EEG: items at 3.5 s, blank at 4.0 s, probe at 5.0 s after cue onset, within about 0.05 s.
Trials, removed components and the reference match the Methods. Amplitudes are of the size of scalp EEG in microvolts. The next
cell checks that EEG and behaviour describe the same trials: the condition code, both answers and the response time.
''')
code('''
rows, wrong = [], []
for p in people:
    for code_, cue in vrwm.CUES.items():
        e = p["info"][p["info"][:, 5] == code_]
        b = main[(main["sub"] == p["sub"]) & (main.cue == cue)].reset_index(drop=True).iloc[:len(e)]   # in recorded order
        same = pd.DataFrame({"code": b.ConditionNumber.values + 1 == e[:, 2], "location": b.correctLoc.values == e[:, 15],
                             "status": b.correctState.values == e[:, 16]})
        rt = np.abs((e[:, 12] - e[:, 11]) / vrwm.FSAMPLE - b.ResponseTimeLocation.values)
        rows.append({"sub": p["sub"], "cue": cue, "n": len(e), "agree": int(same.all(axis=1).sum()), "rt_median_diff": np.median(rt), "rt_over_0.1": int((rt > 0.1).sum())})
        for i in np.flatnonzero(~same.all(axis=1)):
            wrong.append({"sub": p["sub"], "cue": cue, "trial": i + 1, "behaviour_code": b.ConditionNumber[i] + 1, "eeg_code": int(e[i, 2])})
link = pd.DataFrame(rows)
print("EEG trials compared with the behaviour in recorded order:", link.n.sum(), "; code and both answers agree in", link.agree.sum())
print("Median difference of location response time:", round(link.rt_median_diff.max(), 4), "s at most; trials more than 0.1 s apart:", link["rt_over_0.1"].sum())
''','sanity')
md('EEG and behaviour share one trial order and one clock. The few disagreements are the finding below.')
code('''
print("Trials whose condition code in the EEG (trialinfo column 3) differs from the behaviour table (ConditionNumber + 1):")
print(pd.DataFrame(wrong).to_string(index=False))
print("Codes 1 to 4 are valid, 5 to 8 invalid; validity is wrong in", sum(w["behaviour_code"] > 4 for w in wrong), "of", len(wrong))
''','finding-first-stick-trial')
code('''
short = eeg[eeg.trials < 224]
for s in short["sub"]:
    _, marks = vrwm.read_markers(files, s)
    n = marks.value.value_counts()
    row = eeg[eeg["sub"] == s].iloc[0]
    print(f"sub-{s}: cleaned trials stick {row.stick}, avatar {row.avatar} of 112 each; cue onsets in the raw recording "
          f"stick {n.get('s3041', 0)}, avatar {n.get('s3021', 0)} (10 practice trials included)")
agree = link.merge(short[["sub"]]).query("n < 112")
print("The kept trials are the first ones of the block (code and answers agree):", agree[["sub", "cue", "n", "agree"]].to_dict("records"))
print("Participants with all 224 trials after cleaning:", int((eeg.trials == 224).sum()), "of", len(eeg))
print("Largest s.d. over a cleaned trial (uV), top five:", eeg.set_index("sub")["max_trial_sd_uV"].nlargest(5).round(0).to_dict())
''','finding-missing-trials')
code('''
raw = {f.split("/")[0] for f in files if f.endswith("_eeg.eeg")}
beh = {"sub-" + s for s in behaviour["sub"].unique()}
print("Behaviour without EEG:", sorted(beh - raw), "; EEG without behaviour:", sorted(raw - beh))
print("The README says why:", any(s in vrwm.read_bytes(files["README"]).decode() for s in beh - raw))
''','finding-no-eeg')
code('''
print("Files named *_events.tsv or *_events.json:", sum(f.endswith(("_events.tsv", "_events.json")) for f in files))
subs = [p["sub"] for p in people]
with ThreadPoolExecutor(12) as pool:
    named = list(pool.map(lambda s: vrwm.read_markers(files, s)[0], subs))
print("Raw headers (.vhdr) whose DataFile is a file of the dataset:", sum(any(f.endswith("/" + n) for f in files) for n in named), "of", len(named))
print("Example: sub-01 names", named[0])
''','finding-raw-format')
code('''
for name in ["StickCongLocAv", "PeopleCongLocAv", "StickCongStatAv", "PeopleCongStatAv"]:
    print(name, collated[name].head(4).tolist(), "| all values have two decimals:", bool(np.allclose(collated[name], collated[name].round(2), atol=1e-9)))
''','finding-rounded-table')
md('''
**Cue direction, and what the band-pass filter does before the items appear.** The ERP claims need the cued side as the
participant sees it. The behaviour table gives cue side and item side in one frame. As a check against the recordings, the next
cell takes the lateral frontal signal (left minus right ADAN electrodes), which follows horizontal eye position, from the raw
files of the first eight participants with all trials. It is signed so that a shift toward the cued side is positive, before
and after the Methods' 0.5 to 36 Hz two-pass filter.
''')
code('''
chosen = [p for p in people if len(p["info"]) == 224][:8]
with ProcessPoolExecutor(4) as pool:
    lateral = list(pool.map(vrwm.raw_lateral, [(files, p["sub"], p["info"]) for p in chosen]))
t = lateral[0]["t"]
edges = np.arange(3.0, 4.2, 0.1)
for version in ("unfiltered", "band-passed"):
    x = np.stack([r[version] for r in lateral])
    toward = (x[:, 0] - x[:, 1]) / 2                      # cue left minus cue right, by validity
    bins = np.stack([toward[..., (t >= a - 1e-9) & (t < a + 0.1 - 1e-9)].mean(-1) for a in edges], -1)
    print(f"{version}, uV toward the cued side, 0.1 s bins from {edges[0]:.1f} s")
    print("   valid  ", bins[:, 0].mean(0).round(0).astype(int).tolist())
    print("   invalid", bins[:, 1].mean(0).round(0).astype(int).tolist())
    print("   invalid minus valid at 3.3 to 3.5 s, per participant:", (bins[:, 1] - bins[:, 0])[:, 3:5].mean(1).round(0).astype(int).tolist())
print("\\nThe same measure in the authors' cleaned epochs, all 47 participants:")
tc = vrwm.ERP_S[0] + np.arange(people[0]["erp"].shape[-1]) / vrwm.FSAMPLE
L, Rr = ([labels.index(c) for c in side] for side in vrwm.ERP_SETS["ADAN"][:2])
w = (tc >= 3.3) & (tc < 3.5); b = (tc >= 2.8) & (tc <= 3.0)
def cleaned(p, direction, validity):
    m = p["erp"][:, direction, validity].sum((0, 1)) / p["erp_n"][:, direction, validity].sum()
    d = m[L].mean(0) - m[Rr].mean(0)
    return d[w].mean() - d[b].mean()
val = np.array([(cleaned(p, 0, 0) - cleaned(p, 1, 0)) / 2 for p in people])
inv = np.array([(cleaned(p, 0, 1) - cleaned(p, 1, 1)) / 2 for p in people])
test = stats.ttest_rel(inv, val)
print(f"   3.3 to 3.5 s, valid {val.mean():.2f}, invalid {inv.mean():.2f} uV; paired t({len(val) - 1}) = {test.statistic:.2f}, p = {test.pvalue:.1e}")
''','finding-filter-leak')
md('''
Without a filter, valid and invalid trials are the same until the items appear at 3.5 s. Signals move toward the cued side
during the shift, then stay there on valid trials and cross to the other side on invalid ones. That is what eyes that follow the
cue and then the items would give, so the direction labels are right and name the side as the participant sees it.

After the two-pass filter the two conditions differ before any item is shown. A high-pass filter run in both directions
spreads the large deflection at 3.7 s back in time. The authors' cleaned epochs carry this: at 3.3 to 3.5 s they differ by
validity, which nobody could know yet. It bears on the ERP claims, whose window is 3.2 to 3.5 s.
''')
md('## Behaviour, Experiment 1')
md('''
Percent correct per participant, cue type and validity over the 112 main trials of each cue (B1). A is cue type (avatar minus
stick), B is validity (valid minus invalid). The same tests are run on the authors' collated table.
''')
code('''
def cells(column, value=None, summary="mean", keep=None):
    d = main if keep is None else main[main[keep]]
    w = d.groupby(["sub", "cue", "Congruence"])[value or column].agg(summary).unstack([1, 2])
    return [w[c, v].values for c in ("avatar", "stick") for v in ("Congruent", "Incongruent")]

def report(x, name):
    av, ai, sv, si = [np.asarray(v, float) for v in x]
    print(f"{name}: n = {len(av)}; NaN {int(np.isnan(x).sum())}")
    means = {"social": (av + ai) / 2, "non-social": (sv + si) / 2, "valid": (av + sv) / 2, "invalid": (ai + si) / 2,
             "social valid": av, "social invalid": ai, "non-social valid": sv, "non-social invalid": si}
    print("  mean (s.d.):", "; ".join(f"{k} {v.mean():.4f} ({v.std(ddof=1):.3f})" for k, v in means.items()))
    print(vrwm.anova_2x2(av, ai, sv, si).rename(index={"A": "cue type", "B": "validity", "AxB": "interaction"}).round(4).to_string())
    for k, u, v in (("social", av, ai), ("non-social", sv, si)):
        r = stats.ttest_rel(u, v)
        print(f"  {k}, valid against invalid: t({len(u) - 1}) = {r.statistic:.3f}, p = {r.pvalue:.4f}, difference {np.mean(u - v):+.4f}")

def from_table(kind):
    return [collated[f"{c}{v}{kind}Av"].values for c in ("People", "Stick") for v in ("Cong", "Incong")]
''')
LOC=['fig2a-location-no-cue-type-effect','fig2a-location-no-validity-effect','fig2a-location-interaction','fig2a-location-social-no-validity-effect','fig2a-location-nonsocial-worse-valid']
STA=['fig2b-status-no-cue-type-effect','fig2b-status-better-valid','fig2b-status-no-interaction']
md('### Location accuracy (Figure 2A)\n\n'+quote(*LOC))
code('''
report(cells("correctLoc"), "Location accuracy, from the trials")
print()
report(from_table("Loc"), "Location accuracy, from the authors' collated table (two decimals)")
print("\\nPrinted: cue type F = 0.959, p = 0.332; validity F = 0.398, p = 0.531; interaction F = 8.958, p = 0.004; social t = 1.102, p = 0.315; non-social t = -2.251, p = 0.029")
''',*['claim:'+c for c in LOC])
md('''
**Result: all five location claims are reproduced.** From the trials, cue type (p = 0.332) and validity (p = 0.512) have no
effect and they interact (F = 8.68, p = 0.005). Valid and invalid trials do not differ with the social cue (p = 0.349), and
accuracy is lower on valid trials with the non-social cue (0.8965 against 0.9103, p = 0.027). Every mean is within tolerance. The
collated table, rounded to two decimals, gives the printed ANOVA values exactly.
''')
md('### Status accuracy (Figure 2B)\n\n'+quote(*STA))
code('''
report(cells("correctState"), "Status accuracy, from the trials")
print()
report(from_table("Stat"), "Status accuracy, from the authors' collated table (stick to two decimals)")
print("\\nPrinted: cue type F = 0.058, p = 0.811; validity F = 6.196, p = 0.016; interaction F = 0.142, p = 0.798")
''',*['claim:'+c for c in STA])
md('''
**Result: all three status claims are reproduced.** Cue type has no effect (p = 0.859), accuracy is higher on valid trials
(0.6847 against 0.6639, p = 0.018), and there is no interaction (p = 0.687). Every mean is within tolerance. The collated table
gives the printed F values exactly; F = 0.142 has p = 0.708, not the printed 0.798.
''')
RT=['supp-location-rt-no-effects','supp-status-rt-no-effects']
md('### Reaction times (supplement)\n\n'+quote(*RT)+'''

Correct trials only. Reading (a), the mean of each participant's trials, decides the outcome by the criterion; reading (b) is
the median.''')
for cl,col,val,pr in ((RT[0],'correctLoc','ResponseTimeLocation','social 1.029, non-social 1.032, valid 1.028, invalid 1.034; tolerance 0.029 to 0.038'),(RT[1],'correctState','ResponseTimeStatus','social 1.495, non-social 1.456, valid 1.476, invalid 1.475; tolerance 0.034 to 0.039')):
    code(f'''
report(cells("{col}", "{val}", "mean", "{col}"), "(a) mean of correct trials (s)")
print()
report(cells("{col}", "{val}", "median", "{col}"), "(b) median of correct trials (s)")
print("\\nPrinted means (s): {pr}")
''','claim:'+cl)
md('''
**Result: both reaction time claims are partially reproduced.** No effect of cue type, validity or their interaction is found
under either reading (smallest p 0.187 with means, 0.198 with medians). Under reading (a), which decides, the means are 0.13 to
0.25 s above the printed ones and outside tolerance. Under reading (b) all eight are within 0.004 s of the printed values, so the
paper very probably used each participant's median.
''')
E2=['fig2c-exp2-better-valid','supp-exp2-no-cue-type-or-interaction']
md('## Data the authors deposited on OSF\n\n### Experiment 2\n\n'+quote(*E2))
code('''
exp2 = vrwm.read_osf("experiment2")
print("participants:", len(exp2), "; missing values in the accuracies:", int(exp2.filter(like="AvAc").isna().sum().sum()))
for cue in ("Gaze", "Stick"):
    for v in ("Cong", "Incong"):
        assert np.allclose(exp2[f"AvAc{v}{cue}"], (exp2[f"{cue}Ab{v}"] + exp2[f"{cue}Hits{v}"]) / 2, atol=1e-6)
print("accuracy is the mean of hits and correct rejections in every cell: True")
report([exp2.AvAcCongGaze.values, exp2.AvAcIncongGaze.values, exp2.AvAcCongStick.values, exp2.AvAcIncongStick.values], "Experiment 2 accuracy")
print("Printed: validity F = 33.331; cue type F = 2.612, p = 0.111; interaction F = 2.666, p = 0.108")
''',*['claim:'+c for c in E2])
md('''
**Result: both Experiment 2 claims are reproduced.** Accuracy is higher on valid trials (0.626 against 0.582, F = 33.33,
p = 3e-07) with each cue. Cue type (p = 0.111) and the interaction (p = 0.108) are not significant.
''')
md('### Avatar ratings (Table 1)\n\n'+quote('table1-avatars-humanlike'))
code('''
ratings = vrwm.read_osf("godspeed")
ratings.columns = [c.split("   ")[0].strip() for c in ratings.columns]
# Items of each scale: ReadMeData.txt beside the table on OSF (file wnt56).
SCALES = {"anthropomorphism": ["Fake", "Machinelike", "Unconscious", "Artificial", "Moving rigidly"],
          "animacy": ["Dead", "Stagnant", "Mechanical", "Artificial", "Inert", "Apathetic"],
          "likeability": ["Dislike", "Unfriendly", "Unkind", "Unpleasant", "Awful"]}
robot = ratings.Person.str.strip() == "Robot"
print("raters:", ratings.PIDAnon.nunique(), "; rated:", sorted(ratings.Person.str.strip().unique()), "; range", ratings.iloc[:, 4:].min().min(), "to", ratings.iloc[:, 4:].max().max())
for scale, items in SCALES.items():
    score = ratings[items].mean(axis=1)
    a, r = score[~robot].groupby(ratings.PIDAnon).mean(), score[robot].groupby(ratings.PIDAnon).mean()
    print(f"{scale}: avatars {score[~robot].mean():.3f}, robot {score[robot].mean():.3f}; (a) paired over raters t({len(a) - 1}) = "
          f"{stats.ttest_rel(a, r).statistic:.2f}, p = {stats.ttest_rel(a, r).pvalue:.1e}; (b) all ratings p = {stats.ttest_ind(score[~robot], score[robot]).pvalue:.1e}")
''','claim:table1-avatars-humanlike')
md('''
**Result: the avatar rating claim is reproduced.** The six means equal the printed ones to two decimals, and the avatars are rated
higher on all three scales with p < 0.001 under both readings.
''')
md('''
## Time-frequency power

Morlet power of the authors' cleaned epochs, trials with a correct location answer, decibel change from -0.5 to -0.1 s.
''')
code('''
def power(band, cue, validity, span, **k):
    return vrwm.band_power(people, band, cue, validity, **k)[:, :, vrwm.window(*span)]

SHIFT, EYE, ENCODE, PROBE = (2.5, 3.5), (1.5, 2.5), (3.5, 4.0), (5.0, 6.0)

def describe(result, a, b, span, names, top=2, channels=labels):
    times = vrwm.TOI[vrwm.window(*span)]
    if not result["clusters"]:
        print("     no cluster formed")
    for c in result["clusters"][:top]:
        when = times[c["mask"].any(0)]
        print(f"     {'+' if c['sign'] > 0 else '-'} P = {c['p']:.4f}, {c['mask'].any(1).sum()} electrodes, {when[0]:.2f} to {when[-1]:.2f} s ({c['mask'].any(0).sum()} times); "
              f"mean over the cluster {names[0]} {a.mean(0)[c['mask']].mean():+.2f} dB, {names[1]} {b.mean(0)[c['mask']].mean():+.2f} dB")

def test(claim, title, a, b, span, names, k=0, channels=None, variants=True):
    """The script's test under five seeds, then what changes with each choice. Returns the first-seed result."""
    near, chan = neighbours, labels
    if channels is not None:
        idx = [labels.index(c) for c in channels]
        a, b, near, chan = a[:, idx], b[:, idx], neighbours[np.ix_(idx, idx)], channels
    five = [vrwm.cluster_test(a, b, near, s) for s in seeds(claim, k)]
    print(f"{title}: {names[0]} minus {names[1]}, {len(a)} participants, {len(chan)} electrodes, {span[0]} to {span[1]} s")
    describe(five[0], a, b, span, names)
    low, high = [[vrwm.smallest(r, s) for r in five] for s in (-1, 1)]
    print(f"     smallest P under five seeds: negative {min(low):.4f} to {max(low):.4f}, positive {min(high):.4f} to {max(high):.4f}")
    if variants:
        for text, kw in (("no minimum of neighbours", {"min_neighbours": 0}), ("parametric threshold", {"threshold": "parametric"})):
            r = vrwm.cluster_test(a, b, near, seeds(claim, k)[0], **kw)
            print(f"     variant, {text}: negative {vrwm.smallest(r, -1):.4f}, positive {vrwm.smallest(r, 1):.4f}")
    return five[0]
''')
md('### Theta and alpha at encoding (Figure 3)\n\n'+quote('fig3-encoding-theta-up-alpha-down'))
code('''
span = vrwm.window(*ENCODE)
sets = {"anterior": vrwm.ANTERIOR, "posterior": vrwm.POSTERIOR, "all": labels}
curves = {}
for band in vrwm.BANDS:
    for cue in ("avatar", "stick"):
        x = vrwm.band_power(people, band, cue)
        for name, chosen_ in sets.items():
            y = x[:, [labels.index(c) for c in chosen_]].mean(1)
            curves[band, cue, name] = y.mean(0)
            m = y[:, span].mean(1)
            print(f"{band:5s} {cue:6s} {name:9s} mean 3.5 to 4 s {m.mean():+.3f} dB (s.e. {m.std(ddof=1) / len(m)**0.5:.3f}, {int((m > 0).sum())} of {len(m)} above 0); "
                  f"by time {y.mean(0)[span].round(2).tolist()}")
fig, axes = plt.subplots(1, 4, figsize=(13, 2.9), sharey=True)
show = vrwm.TOI >= -0.5
for ax, (band, name) in zip(axes, [(b, s) for b in vrwm.BANDS for s in ("anterior", "posterior")]):
    for cue, colour, text in (("avatar", AVATAR, "social"), ("stick", STICK, "non-social")):
        ax.plot(vrwm.TOI[show], curves[band, cue, name][show], color=colour, label=text)
    ax.axvspan(3.5, 4, color="#e6e6e3", zorder=0); ax.axhline(0, color="#898781", lw=0.8)
    ax.set_title(f"{band}, {name}", loc="left"); ax.set_xlabel("time from cue onset (s)")
axes[0].set_ylabel("power (dB)"); axes[0].legend(); plt.tight_layout(); plt.show()
plotted = np.concatenate([v[show] for k, v in curves.items() if k[2] != "all"])
print(f"plotted range {plotted.min():.2f} to {plotted.max():.2f} dB, all inside the axes")
''','claim:fig3-encoding-theta-up-alpha-down')
md('''
**Result: partially reproduced.** Alpha is below baseline for both cues and both electrode sets (-0.55 to -1.09 dB). Mean theta
over 3.5 to 4 s is above baseline at posterior electrodes (+0.12 and +0.20 dB) but not at anterior ones (-0.03 and -0.06 dB), so
neither reading holds in full. Theta does rise when the items appear, from about -0.8 dB at 3.5 s to a peak of +0.65 to +0.99 dB
near 3.75 s, as the paper describes; it is back below baseline by 4 s, which brings the window's mean near zero.
''')
md('### Cue shift, theta (Figure 4A)\n\n'+quote('fig4a-cue-shift-theta-lower-social')+'\n\n"Pooled" averages all trials of a cue type, as the script does; "mean" is the mean of the valid and invalid averages.')
code('''
for joining in ("pooled", "mean"):
    test("fig4a-cue-shift-theta-lower-social", f"theta, {joining}", power("theta", "avatar", joining, SHIFT), power("theta", "stick", joining, SHIFT), SHIFT, ("social", "non-social"))
print("Printed: P = 0.023, 3.30 to 3.50 s")
''','claim:fig4a-cue-shift-theta-lower-social')
md('''
**Result: reproduced.** A cluster from 3.30 to 3.50 s has lower theta for the social cue (P = 0.021 pooled, 0.022 for the mean; at
most 0.023 under five seeds), below 0.05 and 0.025, and theta over it is below baseline for both cues.
''')
md('### Cue shift, alpha, and the eye contact period\n\n'+quote('cue-shift-alpha-no-difference','eye-contact-no-difference'))
code('''
for joining in ("pooled", "mean"):
    test("cue-shift-alpha-no-difference", f"alpha, {joining}", power("alpha", "avatar", joining, SHIFT), power("alpha", "stick", joining, SHIFT), SHIFT, ("social", "non-social"))
for cue in ("avatar", "stick"):
    m = power("alpha", cue, "pooled", SHIFT).mean((1, 2))
    print(f"alpha over all electrodes and the window, {cue}: {m.mean():+.2f} dB, below 0 in {int((m < 0).sum())} of {len(m)}")
''','claim:cue-shift-alpha-no-difference')
code('''
for joining in ("pooled", "mean"):
    for k, band in enumerate(("alpha", "theta")):
        test("eye-contact-no-difference", f"{band}, {joining}", power(band, "avatar", joining, EYE), power(band, "stick", joining, EYE), EYE, ("social", "non-social"), k=k)
''','claim:eye-contact-no-difference')
md('''
**Result: both are reproduced.** No alpha cluster reaches P < 0.05 in the cue shift (smallest 0.068), and alpha is below baseline for
both cues (-0.86 and -0.82 dB). In the eye contact period the smallest P is 0.078 for alpha, and no theta cluster forms.
''')
ENC=['fig4b-encoding-theta-social-lower-valid','fig4b-encoding-theta-nonsocial-higher-valid']
md('### Encoding, theta (Figure 4B)\n\n'+quote(*ENC))
code('''
theta_social = test("fig4b-encoding-theta-social-lower-valid", "theta, social cue", power("theta", "avatar", "valid", ENCODE), power("theta", "avatar", "invalid", ENCODE), ENCODE, ("valid", "invalid"))
print("Printed: P = 0.012, 3.60 to 4.00 s")
''','claim:'+ENC[0])
code('''
theta_stick = test("fig4b-encoding-theta-nonsocial-higher-valid", "theta, non-social cue", power("theta", "stick", "valid", ENCODE), power("theta", "stick", "invalid", ENCODE), ENCODE, ("valid", "invalid"))
print("Printed: P = 0.044, 3.60 to 3.70 s")
''','claim:'+ENC[1])
md('''
**Result: both are reproduced, the second on an assumption.** With the social cue a cluster has lower theta on valid trials
(P = 0.012; 0.007 to 0.012 under five seeds), below 0.05 and 0.025. With the non-social cue a cluster at 3.60 to 3.70 s has higher
theta on valid trials with P = 0.043 (0.043 to 0.048). That is below 0.05 but not below 0.025. It counts as significant only
when the P of one tail is held against 0.05, as the paper's own P = 0.044 must have been. A two-sided P would be about 0.09.
''')
md('### Where the theta effects are\n\n'+quote('encoding-theta-topography'))
code('''
info_ = {}
for name, result, sign in (("social", theta_social, -1), ("non-social", theta_stick, 1)):
    c = next(c for c in result["clusters"] if c["sign"] == sign)
    who = [labels[i] for i in np.flatnonzero(c["mask"].any(1))]
    info_[name] = (c["mask"].any(0).sum(), who)
    print(f"{name}: P = {c['p']:.4f}; {c['mask'].any(0).sum()} time points, {len(who)} electrodes: {' '.join(who)}")
    print("   outside the posterior list of Figure 3:", [x for x in who if x not in vrwm.POSTERIOR])
order = vrwm.ANTERIOR + [c for c in labels if c not in vrwm.ANTERIOR + vrwm.POSTERIOR] + vrwm.POSTERIOR
idx = [labels.index(c) for c in order]
fig, axes = plt.subplots(1, 2, figsize=(9, 5), sharey=True)
for ax, (title, r) in zip(axes, (("social cue", theta_social), ("non-social cue", theta_stick))):
    im = ax.imshow(r["t"][idx], aspect="auto", cmap="RdBu_r", vmin=-5, vmax=5, extent=(3.475, 4.025, len(idx) - 0.5, -0.5))
    y, x = np.nonzero(r["clusters"][0]["mask"][idx]); ax.plot(vrwm.TOI[vrwm.window(*ENCODE)][x], y, ".", color="#0b0b0b", ms=3)
    ax.set_title(f"theta, valid minus invalid, {title}", loc="left"); ax.set_xlabel("time from cue onset (s)"); ax.grid(False)
axes[0].set_yticks([12, 30, 47], ["anterior", "central", "posterior"]); fig.colorbar(im, ax=axes, label="t (dots: the cluster)"); plt.show()
print("range of t:", round(min(theta_social["t"].min(), theta_stick["t"].min()), 2), "to", round(max(theta_social["t"].max(), theta_stick["t"].max()), 2),
      "; values beyond the colour scale:", int((np.abs(np.r_[theta_social["t"], theta_stick["t"]]) > 5).sum()))
''','claim:encoding-theta-topography')
md('''
**Result: reproduced, on the same assumption as the non-social cluster.** The social cluster covers 8 time points and 40 electrodes,
frontal to occipital. The non-social one covers 3 time points and 8 electrodes, all in the posterior list.
''')
INT=['encoding-theta-interaction-all-electrodes','encoding-theta-interaction-occipital']
md('### Does the theta effect differ between cues?\n\n'+quote(*INT))
code('''
diff = {(b, c): power(b, c, "valid", ENCODE) - power(b, c, "invalid", ENCODE) for b in vrwm.BANDS for c in ("avatar", "stick")}
test("encoding-theta-interaction-all-electrodes", "theta, valid minus invalid", diff["theta", "avatar"], diff["theta", "stick"], ENCODE, ("social", "non-social"))
print("Printed: P > 0.10")
''','claim:'+INT[0])
code('''
union = [c for c in labels if c in vrwm.SOCIAL_CLUSTER + vrwm.NONSOCIAL_CLUSTER]
common = [c for c in labels if c in vrwm.SOCIAL_CLUSTER and c in vrwm.NONSOCIAL_CLUSTER]
for title, chosen_ in (("(a) union of the legend's lists", union), ("(b) the legend's non-social list", vrwm.NONSOCIAL_CLUSTER),
                       ("(c) common to both", common), ("variant, the 19 electrodes of the authors' script", vrwm.SCRIPT_OCCIPITAL)):
    test("encoding-theta-interaction-occipital", title, diff["theta", "avatar"], diff["theta", "stick"], ENCODE, ("social", "non-social"), channels=chosen_)
print("Printed: P = 0.046")
''','claim:'+INT[1])
md('''
**Result: both are reproduced.** Over all electrodes no cluster reaches P < 0.05 (smallest 0.119). Over the electrodes of the Figure 4
legend the validity effect is higher for the non-social cue under all three readings (P = 0.030, 0.023 and 0.006), and readings
(b) and (c) stay below 0.025 under every seed. The authors' script uses 19 posterior electrodes, not the legend's; it gives
P = 0.047 (0.047 to 0.054), close to the printed 0.046.
''')
ALP=['fig4c-encoding-alpha-social-lower-valid','fig4c-encoding-alpha-nonsocial-lower-valid','encoding-alpha-no-interaction']
md('### Encoding, alpha (Figure 4C)\n\n'+quote(*ALP))
code('''
test("fig4c-encoding-alpha-social-lower-valid", "alpha, social cue", power("alpha", "avatar", "valid", ENCODE), power("alpha", "avatar", "invalid", ENCODE), ENCODE, ("valid", "invalid"))
print("Printed: P = 0.002")
''','claim:'+ALP[0])
code('''
test("fig4c-encoding-alpha-nonsocial-lower-valid", "alpha, non-social cue", power("alpha", "stick", "valid", ENCODE), power("alpha", "stick", "invalid", ENCODE), ENCODE, ("valid", "invalid"))
print("Printed: P < 0.001")
''','claim:'+ALP[1])
code('''
test("encoding-alpha-no-interaction", "alpha, valid minus invalid", diff["alpha", "avatar"], diff["alpha", "stick"], ENCODE, ("social", "non-social"))
print("Printed: P > 0.20")
''','claim:'+ALP[2])
md('''
**Result: all three are reproduced.** Alpha is lower on valid trials with the social cue (P at most 0.0014 over five seeds) and with the
non-social cue (at most 0.0010). The effect does not differ between cues (smallest P 0.141, where the paper prints P > 0.20).
''')
md('### Probe\n\n'+quote('probe-no-validity-effect'))
code('''
k = 0
for cue, name in (("avatar", "social"), ("stick", "non-social")):
    for band in ("alpha", "theta"):
        test("probe-no-validity-effect", f"{band}, {name} cue", power(band, cue, "valid", PROBE), power(band, cue, "invalid", PROBE), PROBE, ("valid", "invalid"), k=k)
        k += 1
n = np.array([[p["count"][c, v, 1][:, vrwm.window(*PROBE)].min() / p["count"][c, v, 1].max() for c in (0, 1) for v in (0, 1)] for p in people])
print(f"share of a condition's trials with a value at every time from 5 to 6 s: lowest {n.min():.3f}")
''','claim:probe-no-validity-effect')
md('''
**Result: reproduced.** No cluster reaches P < 0.05 in any of the four tests; the smallest P is 0.114, in line with "all P values > 0.1".
''')
code('''
print("All trials, whatever the location answer (the paper uses correct ones). Smallest P, negative and positive:")
for claim, band, cue in (("fig4b-encoding-theta-social-lower-valid", "theta", "avatar"), ("fig4b-encoding-theta-nonsocial-higher-valid", "theta", "stick"),
                         ("fig4c-encoding-alpha-social-lower-valid", "alpha", "avatar"), ("fig4c-encoding-alpha-nonsocial-lower-valid", "alpha", "stick")):
    r = vrwm.cluster_test(power(band, cue, "valid", ENCODE, answers="all"), power(band, cue, "invalid", ENCODE, answers="all"), neighbours, seeds(claim)[0])
    print(f"  {band}, {cue}: {vrwm.smallest(r, -1):.4f}, {vrwm.smallest(r, 1):.4f}")
''')
ERP=['supp-edan-absent','supp-adan-cue-type','supp-adan-laterality-reversed','supp-adan-no-interaction']
md('''
## ERP of the supplement

'''+quote(*ERP)+'''

P1: baseline 200 to 0 ms before the cue shift at 3 s. Reading (a) takes correct trials, reading (b) all clean trials. The last two
blocks of each table are a variant with time zero at 2.5 s, 500 ms before the shift, for the reason shown after them.
''')
code('''
def erp_report(component, answers, zero):
    e = vrwm.erp_means(people, component, answers, zero)
    m = lambda word: np.mean([v for k, v in e.items() if word in k])
    print(f"{component}, {answers} trials, time zero {zero} s: stick {m('stick'):+.4f}, gaze {m('avatar'):+.4f}, ipsilateral {m('ipsi'):+.4f}, contralateral {m('contra'):+.4f} uV")
    table = vrwm.anova_2x2(e["avatar", "contra"], e["avatar", "ipsi"], e["stick", "contra"], e["stick", "ipsi"])
    print(table.rename(index={"A": "cue type", "B": "laterality", "AxB": "interaction"})[["F", "df", "p", "eta_p2"]].map(lambda v: f"{v:.4g}").to_string())

for zero in (3.0, 2.5):
    for answers in ("correct", "all"):
        erp_report("EDAN", answers, zero)
print("Printed: cue type F = 2.025, p = 0.162; laterality F = 0.078, p = 0.781; interaction F = 3.968, p = 0.052")
''','claim:'+ERP[0])
code('''
for zero in (3.0, 2.5):
    for answers in ("correct", "all"):
        erp_report("ADAN", answers, zero)
print("Printed: stick 0.4105, gaze 0.0815, F = 10.817, p = 0.002; contralateral 0.6450, ipsilateral -0.1532, F = 63.688; interaction F = 2.773, p = 0.103")
''',*['claim:'+c for c in ERP[1:]])
code('''
target = {"stick": 0.4105, "avatar": 0.0815, "contra": 0.6450, "ipsi": -0.1532}
print("Distance of the four ADAN means from the printed ones (root mean square, uV), all clean trials, by time zero:")
for zero in np.arange(2.4, 3.11, 0.1).round(1):
    e = vrwm.erp_means(people, "ADAN", "all", zero)
    m = {w: np.mean([v for k, v in e.items() if w in k]) for w in target}
    print(f"  {zero:.1f} s: {np.sqrt(np.mean([(m[w] - target[w])**2 for w in target])):.3f}   " + ", ".join(f"{w} {v:+.2f}" for w, v in m.items()))
fig, axes = plt.subplots(1, 2, figsize=(11, 3), sharey=True)
low, high = 0, 0
for ax, zero in zip(axes, (3.0, 2.5)):
    for cue, colour, text in (("avatar", AVATAR, "gaze"), ("stick", STICK, "stick")):
        waves = [vrwm.erp_wave(people, ["P7", "PO7", "P8", "PO8"], cue, d, zero) for d in (0, 1)]
        t, y = waves[0][0], (waves[0][1] + waves[1][1]).mean(0) / 2
        ax.plot(1000 * t, y, color=colour, label=text); low, high = min(low, y.min()), max(high, y.max())
        print(f"time zero {zero} s, {text}: largest posterior peak at {1000 * t[y.argmax()]:.0f} ms")
    ax.axhline(0, color="#898781", lw=0.8); ax.set_title(f"posterior electrodes, time zero at {zero} s", loc="left"); ax.set_xlabel("time (ms)")
axes[0].set_ylabel("amplitude (uV)"); axes[0].legend(); plt.tight_layout(); plt.show()
print(f"plotted range {low:.2f} to {high:.2f} uV, all inside the axes")
print("Supplementary Figure 5, read by eye: the largest peak is near 1500 ms after its 'cue shift starts', and the stick trough near 780 ms.")
''')
md('''
**Result: the EDAN claim is partially reproduced, the ADAN cue type and laterality claims are not reproduced, and the ADAN interaction
claim is reproduced.** With time zero at the cue shift (3 s), both readings agree. EDAN: no laterality effect (p = 0.64 and 0.47) and no
interaction (p = 0.13 and 0.11), so no EDAN, but a large effect of cue type (F = 62.6 and 65.2). ADAN: gaze is more positive
than stick (0.45 against -0.02 uV with correct trials), and ipsilateral more positive than contralateral (1.36 against -0.93 uV),
each the reverse of the printed result. The interaction is absent (p = 0.46 and 0.49).

With time zero at 2.5 s the directions are the printed ones: stick above gaze (F = 9.9 and 10.9, printed 10.8) and contralateral above
ipsilateral. The four means come close to the printed ones only for time zero near 2.4 to 2.5 s, and the largest posterior peak
falls near 1500 ms, where Supplementary Figure 5 has it, against 1000 ms with time zero at 3 s. The supplement's ERP was
probably cut with a time zero about 500 ms before the cue shift. The match is not exact (laterality F = 34 against 63.7, and the
interaction is significant), and no ERP script is deposited, so this is not settled. In either case the lateral
frontal signal in this window also holds eye position and the filter's leak shown in the data check.
''')
md('''
## Summary

| Claim | Outcome |
|---|---|
| Location accuracy: cue type, validity, interaction, social, non-social | Reproduced (5) |
| Status accuracy: cue type, validity, interaction | Reproduced (3) |
| Reaction times: location, status | Partially reproduced (2): no effects, but means match the paper only as medians |
| Experiment 2: validity; cue type and interaction | Reproduced (2) |
| Avatar ratings | Reproduced |
| Theta up and alpha down at encoding | Partially reproduced: anterior theta averages about 0 dB |
| Cue shift: theta lower for social; no alpha difference; eye contact period | Reproduced (3) |
| Encoding theta: social lower on valid | Reproduced |
| Encoding theta: non-social higher on valid; topography | Reproduced (2), assuming one tail's P is held against 0.05 |
| Encoding theta: no interaction over all electrodes; interaction at occipital ones | Reproduced (2) |
| Encoding alpha: social, non-social, no interaction | Reproduced (3) |
| Probe: no validity effect | Reproduced |
| EDAN absent | Partially reproduced: no lateral effect, but a cue type effect |
| ADAN: cue type; laterality | Not reproduced (2): both have the opposite sign |
| ADAN: no interaction | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

**Differences from the paper's method.** The EEG claims start from the authors' cleaned epochs, not from the raw recordings. The
wavelet and cluster routines are Python versions of the FieldTrip functions the script calls, so the random permutations differ.

**About the dataset.** It is complete enough to repeat nearly every test, with P values close to the printed ones. Problems found:
the cleaned epochs carry a filter leak that separates valid from invalid trials before the items appear; the first stick trial is
coded as condition 1 in seven participants where the behaviour says otherwise; three participants lack the last trials of one
block, with no note; two have behaviour and no EEG, with no reason given; there are no events files, and the raw headers name files
that are not in the dataset; and the collated accuracies are rounded.
''')
PY
cd $TMPDIR && v/bin/python -m pip --version >/dev/null 2>&1; uv pip install -q --python v/bin/python pyyaml nbformat nbclient && v/bin/python build.py nb1.py
cd entries/gregory-2021
printf 'matplotlib\nnumba\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: gregory-2021
type: reproduction
title: Socially and non-socially cued working memory in virtual reality, EEG and behaviour (Gregory et al. 2021)
description: Tests the findings of Gregory, Wang and Kessler (2021) on OpenNeuro ds003702, which holds the EEG
  of 47 and the behaviour of 49 participants who remembered objects cued by an avatar's gaze or by a stick. It
  repeats the accuracy and reaction time analyses, the cluster permutation tests on theta and alpha power during
  the cue shift, encoding and retrieval, and the event-related potentials of the supplement, from the authors'
  cleaned epochs and with their scripts' settings. Experiment 2 and the avatar ratings are tested on the tables
  the authors put on OSF.
license: Apache-2.0
notebooks:
- path: reproduce_gregory_2021.ipynb
  title: Reproducing Gregory et al. (2021) from OpenNeuro ds003702
  runtime_minutes: 7
helpers:
- vrwm.py
related:
- id: openneuro:ds003702/1.0.2
  relation: uses_data
- id: doi:10.1093/scan/nsab123
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/gregory-2021 2>&1 | tail -3; date -u; time python tools/entry.py run entries/gregory-2021 2>&1 | tail -25
```

```
wrote gregory-2021/requirements.lock.txt (Python 3.13, with hashes)
Wed Dec 30 06:44:59 UTC 2026
Installed kernelspec registry-gregory-2021 in executed/gregory-2021/.venv/share/jupyter/kernels/registry-gregory-2021
pass  reproduce_gregory_2021.ipynb  (271 s)

real	4m37.457s
user	8m2.153s
sys	1m34.703s
```

**Agent**

The full run from a clean environment passed in 4.5 minutes. Now I'm checking the executed outputs against each conclusion, and looking at the figures.

**Agent calls Bash**

```bash
cd  sed -i 's/STICK, AVATAR = "#eb6834", "#2a78d6"/STICK, AVATAR = "#f47230", "#257de0"/' $TMPDIR/nb1.py; python3 - <<'E'
import json,base64,os
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'));k=0
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code':continue
  print('#####',i,c['metadata'].get('tags'))
  for o in c['outputs']:
    if 'text' in o: print(''.join(o['text']))
    if 'data' in o and 'image/png' in o['data']: open(f"{os.environ['TMPDIR']}/fig{k}.png",'wb').write(base64.b64decode(o['data']['image/png']));k+=1
E
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/bhcb53uuz.txt

Preview (first 2KB):
##### 1 None
502 files in snapshot 1.0.2; behaviour of 49 participants, EEG of 47, loaded in 196 s

##### 3 ['sanity']
Behaviour: main trials per participant, cue and validity, distinct values: [56]
  Congruence {'Congruent': 5488, 'Incongruent': 5488}
  Gaze {'Right': 5488, 'Left': 5488}
  ItemSide {'Right': 5488, 'Left': 5488}
  SameLoc {'Yes': 5488, 'No': 5488}
  validity equals 'cue side is item side' in every trial: True
  participants whose answers repeat another's, trial for trial: 0
  reaction times (s): {'ResponseTimeLocation': {'min': 0.012, '50%': 1.012, 'max': 141.69}, 'ResponseTimeStatus': {'min': 0.012, '50%': 1.475, 'max': 27.588}}
  trials over 10 s: location 17 , status 18

  collated table: 49 participants, {'Female': 33, 'Male': 16} mean age 20.9 | paper: 49, 33 female, 16 male, mean age 21

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/gregory-2021 2>&1 | tail; ls $TMPDIR/fig*; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings'])[:5000]);print(json.dumps(s['properties'].get('inputs'))[:900])"
```

```
0 error(s)
/tmp/claude-1001/fig0.png
/tmp/claude-1001/fig1.png
/tmp/claude-1001/fig2.png
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check t
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/bhcb53uuz.txt; head -c 20500 $F | tail -c 17500
```

```
5.11            7.53   4.90            71.51
 18     224    112     112      213         6.0       3.50     4.03     5.04         5.06            7.57   3.94             4.96
 19     224    112     112      212        15.0       3.51     4.03     5.04         5.07            7.61   4.79            44.44
 20     224    112     112      210        12.0       3.50     4.03     5.04         5.07            7.73  13.58           322.48
 21     224    112     112      223        14.0       3.51     4.03     5.04         5.06            7.59   5.94            22.08
 22     224    112     112      199        16.0       3.51     4.03     5.04         5.06            7.30   3.87            18.67
 23     224    112     112      218        13.0       3.51     4.04     5.04         5.07            7.63   6.58            11.74
 24     224    112     112      217         7.0       3.51     4.03     5.04         5.07            7.66   6.53            87.02
 25     224    112     112      205        13.0       3.51     4.04     5.04         5.07            7.54   4.26            55.14
 26     224    112     112      143        18.0       3.51     4.04     5.04         5.13            7.25   6.40            67.63
 27     224    112     112      157        18.0       3.51     4.04     5.04         5.07            7.14   5.30            35.24
 28     224    112     112      221         8.0       3.51     4.03     5.04         5.07            7.51   6.92             8.26
 29     224    112     112      205        13.0       3.51     4.03     5.04         5.06            7.55   6.58            11.09
 30     224    112     112      214         8.0       3.51     4.03     5.04         5.06            7.57   7.04            11.46
 31     224    112     112      221         5.0       3.51     4.03     5.04         5.06            7.56   5.32            12.54
 32     224    112     112      216         2.0       3.51     4.04     5.04         5.07            7.56   6.74            35.97
 33  
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c/tool-results/bhcb53uuz.txt; tail -c +20501 $F
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

```
cue-shift-theta-lower-social']
theta, pooled: social minus non-social, 47 participants, 61 electrodes, 2.5 to 3.5 s
     - P = 0.0206, 34 electrodes, 3.30 to 3.50 s (5 times); mean over the cluster social -0.78 dB, non-social -0.13 dB
     + P = 0.2597, 4 electrodes, 3.00 to 3.00 s (1 times); mean over the cluster social -0.19 dB, non-social -0.65 dB
     smallest P under five seeds: negative 0.0202 to 0.0222, positive 0.2486 to 0.2597

     variant, no minimum of neighbours: negative 0.0318, positive 0.1850

     variant, parametric threshold: negative 0.0182, positive 0.2336

theta, mean: social minus non-social, 47 participants, 61 electrodes, 2.5 to 3.5 s
     - P = 0.0222, 32 electrodes, 3.30 to 3.50 s (5 times); mean over the cluster social -0.74 dB, non-social -0.16 dB
     + P = 0.0694, 15 electrodes, 2.90 to 3.10 s (5 times); mean over the cluster social -0.19 dB, non-social -0.65 dB
     smallest P under five seeds: negative 0.0188 to 0.0230, positive 0.0652 to 0.0832

     variant, no minimum of neighbours: negative 0.0306, positive 0.0774

     variant, parametric threshold: negative 0.0182, positive 0.0744
Printed: P = 0.023, 3.30 to 3.50 s

[... 273 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('nb1.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('(0.6847 against 0.6639, p = 0.018)','(0.6848 against 0.6640, p = 0.018)')
r('collated table, rounded to two decimals, gives the printed ANOVA values exactly.','collated table, rounded to two decimals, gives the printed ANOVA values exactly, and p = 0.315 for the social cue with t = 1.015, so the\nprinted t = 1.102 is a slip.')
r('the means are 0.13 to\n0.25 s above the printed ones','the means are 0.15 to\n0.21 s above the printed ones')
r('all eight are within 0.004 s of','all eight are within 0.003 s of')
r('from about -0.8 dB at 3.5 s to a peak of +0.65 to +0.99 dB\nnear 3.75 s','from -0.5 to -1.0 dB at 3.5 s to a peak of +0.65 to +0.99 dB\nnear 3.75 s')
r('no cluster reaches P < 0.05 (smallest 0.119)','no cluster reaches P < 0.05 (P = 0.119; 0.117 to 0.127 over five seeds)')
r('A two-sided P would be about 0.09.','A two-sided P would be about 0.09. The cluster also needs the\nscript\'s minimum of two neighbours: without it P is 0.068.')
r('three participants lack the last trials of one\nblock, with no note;','three participants lack the last trials of one\nblock, two because the recording stops early, with no note;')
r('ax.set_title(f"theta, valid minus invalid, {title}", loc="left")','ax.set_title(title, loc="left")')
r('label="t (dots: the cluster)")','label="theta, valid minus invalid, t (dots: the cluster)")')
r('print("Neighbours per channel:", neighbours.sum(1).min(), "to", neighbours.sum(1).max(), "; symmetric:", bool((neighbours == neighbours.T).all()))',
'''alone = [c for c, k in zip(labels, neighbours.sum(1)) if k == 0]
print("Neighbours per channel:", neighbours.sum(1).min(), "to", neighbours.sum(1).max(), "; symmetric:", bool((neighbours == neighbours.T).all()),
      "; channels with none in the authors' file, which no cluster can hold:", alone)''')
r('''        print(f"time zero {zero} s, {text}: largest posterior peak at {1000 * t[y.argmax()]:.0f} ms")''','''        early = t < (4.0 - zero)
        print(f"time zero {zero} s, {text}: largest posterior peak {y.max():.1f} uV at {1000 * t[y.argmax()]:.0f} ms; lowest point before 4.0 s {y[early].min():.1f} uV at {1000 * t[early][y[early].argmin()]:.0f} ms")''')
r('falls near 1500 ms, where Supplementary Figure 5 has it, against 1000 ms with time zero at 3 s.','falls near 1500 ms and the stick trough near 780 ms, where Supplementary Figure 5 has them, against 1000 and 280 ms with time zero at 3 s.')
r("md('''\nThe paper's timeline holds in the EEG","""code('''
print("Files read and their checksums (id in the snapshot):")
for name in [vrwm.BEHAVIOUR + "dataTablestudyBehaviouralVRCollated.csv", "code/neighbours.mat", "README"] + [vrwm.PROCESSED.format(p["sub"]) for p in people]:
    print(" ", name.split("EEGPreprocessedDataTableStudy/")[-1], files[name]["id"])
tables = sorted(f for f in files if f.endswith("_trial_results.csv"))
print(" ", len(tables), "trial tables; SHA-256 of their ids joined in name order:", hashlib.sha256("".join(files[f]["id"] for f in tables).encode()).hexdigest()[:16])
''','sanity')
md('''\nThe paper's timeline holds in the EEG""")
r('import io, time, zlib','import hashlib, io, time, zlib')
open('nb1.py','w').write(s)
E
v/bin/python build.py nb1.py
cd  (time python tools/entry.py run entries/gregory-2021) > $TMPDIR/run.log 2>&1; tail -5 $TMPDIR/run.log
python3 - <<'E'
import json
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code':
    t=''.join(''.join(o.get('text',[])) for o in c['outputs'])
    for l in t.splitlines():
      if any(k in l for k in('Neighbours per','largest posterior','trial tables;','P = 0.0432','invalid minus valid','stderr','0.9594','ADAN, correct trials, time zero 3')): print(l)
E
```

**Agent calls Bash**

```bash
cd  cat > entries/gregory-2021/README.md <<'E'
# Gregory, Wang & Kessler (2021) from OpenNeuro ds003702

Tests the findings of [Gregory et al. (2021)](https://doi.org/10.1093/scan/nsab123) on
[OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2. Participants in
virtual reality remembered kitchen items cued by an avatar's gaze or by a moving stick. The dataset holds the EEG of
47 participants, raw and as the authors cleaned it, the behaviour of 49, and the authors' scripts.

| Claim | Outcome |
|---|---|
| Location accuracy: cue type, validity, interaction, each cue (five claims) | Reproduced |
| Status accuracy: cue type, validity, interaction (three claims) | Reproduced |
| Reaction times, location and status (two claims) | Partially reproduced |
| Experiment 2 (two claims) and avatar ratings, on the authors' OSF tables | Reproduced |
| Theta rises and alpha falls at encoding | Partially reproduced |
| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced |
| Encoding theta: lower on valid trials with the social cue | Reproduced |
| Encoding theta: higher on valid trials with the non-social cue; topography (two claims) | Reproduced, on an assumption |
| Encoding theta: no interaction over all electrodes, an interaction over occipital ones (two claims) | Reproduced |
| Encoding alpha: lower on valid trials with each cue, no interaction (three claims) | Reproduced |
| Probe: no effect of validity | Reproduced |
| Supplement, EDAN absent | Partially reproduced |
| Supplement, ADAN: cue type; laterality (two claims) | Not reproduced |
| Supplement, ADAN: no interaction | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The assumption is that the P of one tail of the cluster test is held against 0.05, as the paper's P = 0.044 implies.
The two ADAN effects have the opposite sign when time zero is the cue shift at 3 s. They have the printed sign, and the
waveforms look like the supplement's figures, when time zero is 2.5 s.

Checks made on the data: trial counts, the timeline of the EEG events, the average reference, duplicate recordings, the
match of every EEG trial with the behaviour (condition, answers, response time), and the cue direction, from the raw
signals of eight participants. The problems found are in the attempt record,
[`attempts/gregory-2021-01.yaml`](../../attempts/gregory-2021-01.yaml).

- `reproduce_gregory_2021.ipynb`: the analysis. It takes about five minutes, most of it reading 27 GB of EEG into memory
  a few files at a time.
- `vrwm.py`: reading the snapshot, Morlet power and the cluster permutation test as FieldTrip computes them, the 2 by 2
  ANOVA and the ERP measures. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/rec.py <<'PY'
import yaml,textwrap
NB='reproduce_gregory_2021.ipynb'
O=[]
def o(c,out,notes,dev=None,**k):
    d={'claim':c,'outcome':out,'notebook':NB,'output':'claim:'+c}; d.update(k); d['notes']=' '.join(notes.split())
    if dev: d['deviations']=[' '.join(x.split()) for x in dev]
    O.append(d)
R,Pa,N='reproduced','partially_reproduced','not_reproduced'
RAW="Accuracies are computed from the trial tables. The authors' collated table, rounded to two decimals, is shown beside them."
o('fig2a-location-no-cue-type-effect',R,'F(1,48) = 0.959, p = 0.332, as printed. Social minus non-social is -0.010.',[RAW],measured=[0.8932,0.9034])
o('fig2a-location-no-validity-effect',R,'F(1,48) = 0.436, p = 0.512; the collated table gives the printed F = 0.398, p = 0.531. Valid minus invalid is -0.004.',[RAW],measured=[0.8965,0.9001])
o('fig2a-location-interaction',R,'F(1,48) = 8.68, p = 0.0050; valid minus invalid is +0.0066 with the social and -0.0138 with the non-social cue. The collated table gives the printed F = 8.958, p = 0.004.',[RAW])
o('fig2a-location-social-no-validity-effect',R,'t(48) = 0.945, p = 0.349, difference 0.0066. The collated table gives t = 1.015, p = 0.315, so the printed P is right and the printed t = 1.102 is a slip.',[RAW],measured=[0.8965,0.8899])
o('fig2a-location-nonsocial-worse-valid',R,'t(48) = -2.287, p = 0.027, difference -0.0138. The collated table gives the printed t = -2.251, p = 0.029.',[RAW],measured=[0.8965,0.9103])
o('fig2b-status-no-cue-type-effect',R,'F(1,48) = 0.032, p = 0.859, difference -0.002. The collated table gives the printed F = 0.058, p = 0.811.',[RAW],measured=[0.6735,0.6753])
o('fig2b-status-better-valid',R,'F(1,48) = 5.96, p = 0.018. The collated table gives the printed F = 6.196, p = 0.016.',[RAW],measured=[0.6848,0.6640])
o('fig2b-status-no-interaction',R,'F(1,48) = 0.164, p = 0.687. The collated table gives the printed F = 0.142, whose p is 0.708, not the printed 0.798.',[RAW])
Q="Question for the paper's authors. Were reaction times summarised by each participant's median?"
o('supp-location-rt-no-effects',Pa,'No effect under reading (a), the mean, which decides by the criterion (cue type p = 0.419, validity p = 0.926, interaction p = 0.328), but the four means are 0.15 to 0.18 s above the printed ones. Under reading (b), the median, no effect is found either (p = 0.893, 0.385, 0.899) and the means are 1.029, 1.032, 1.027 and 1.034 s, the printed values within 0.001 s. The difference is in the summary, not in the data. '+Q,["The paper does not say how a participant's trials are summarised, and the criterion judges on the mean."],measured=[1.2103,1.1778,1.1955,1.1926])
o('supp-status-rt-no-effects',Pa,'No effect under reading (a), the mean, which decides by the criterion (cue type p = 0.187, validity p = 0.634, interaction p = 0.382), but the four means are 0.19 to 0.21 s above the printed ones. Under reading (b), the median, no effect is found either (p = 0.272, 0.834, 0.198) and the means are 1.498, 1.456, 1.479 and 1.475 s, within 0.003 s of the printed values. '+Q,["The paper does not say how a participant's trials are summarised, and the criterion judges on the mean."],measured=[1.7032,1.6450,1.6791,1.6691])
o('fig2c-exp2-better-valid',R,'F(1,59) = 33.33, p = 3e-07, as printed. Valid trials are better with the social (0.615 against 0.580, p = 0.0005) and the non-social cue (0.638 against 0.583, p = 2e-06).',["Tested on the authors' table of accuracies per participant, not on the raw trial files."],measured=[0.6263,0.5816])
o('supp-exp2-no-cue-type-or-interaction',R,'Cue type F(1,59) = 2.612, p = 0.111; interaction F = 2.666, p = 0.108, as printed.',["Tested on the authors' table of accuracies per participant, not on the raw trial files."],measured=[0.5975,0.6104])
CL="The authors' cleaned epochs (data_ica.mat) are used, reading (a) of E1. All 47 participants with EEG enter, as in the deposited script."
PORT="The wavelet and cluster routines are Python versions of the FieldTrip 20191028 functions the authors' script calls, so the permutations differ."
SC="Details the paper leaves open follow the deposited script (code/Analysis_MatlabScript_Fieldtrip.txt). Clusters need two neighbouring channels (cfg.minnbchan = 2), neighbours come from code/neighbours.mat, the cluster-forming threshold is nonparametric_common, and CPz is not a channel."
AS="Assumed that the P of a cluster's own tail is held against 0.05. The Methods give \"critical alpha = P < 0.05\" and the paper calls P = 0.044 significant, which needs this reading. The script sets cfg.alpha = 0.025 with no correction of P, under which neither its P nor this one is significant."
QA="Question for the paper's authors. Are the printed cluster P values those of one tail, held against 0.05?"
JO="Trials of a cue type are averaged together (reading a, the script's); reading (b), the mean of the valid and invalid averages, is shown and agrees."
E=[CL,PORT,SC]
o('fig3-encoding-theta-up-alpha-down',Pa,"Mean over 3.5 to 4 s. Alpha is below baseline for both cues, anterior -0.55 and -0.71 dB, posterior -0.91 and -1.09 dB (social, non-social). Theta is above it at posterior electrodes (+0.12 and +0.20 dB) and not at anterior ones (-0.03 and -0.06 dB), so reading (a) and reading (b) each fail on anterior theta. Theta does rise at item onset, from between -0.5 and -1.0 dB at 3.5 s to between +0.65 and +0.99 dB near 3.75 s, for both cues and both electrode sets, and is below baseline again at 4 s.",[CL,"The wavelet routine is a Python version of FieldTrip's."])
o('fig4a-cue-shift-theta-lower-social',R,'One cluster, 3.30 to 3.50 s, 34 electrodes, P = 0.0206 (0.0202 to 0.0222 under five seeds; printed 0.023). Theta over it is -0.78 dB for the social and -0.13 dB for the non-social cue. With the mean of the valid and invalid averages P = 0.0222 (0.0188 to 0.0230). It passes both 0.05 and 0.025. Without a minimum of neighbours P is 0.032.',E+[JO])
o('cue-shift-alpha-no-difference',R,'Smallest cluster P 0.0832 (0.0832 to 0.0862 under five seeds), or 0.0728 (0.0684 to 0.0728) with the mean of the valid and invalid averages. Alpha over all electrodes and the window is -0.86 dB for the social and -0.82 dB for the non-social cue.',E+[JO])
o('eye-contact-no-difference',R,'Smallest cluster P for alpha 0.111 (0.107 to 0.113 under five seeds), or 0.081 (0.078 to 0.087) with the mean of the valid and invalid averages. No theta cluster forms.',E+[JO])
o('fig4b-encoding-theta-social-lower-valid',R,'One cluster, 3.65 to 4.00 s, 40 electrodes, P = 0.0122 (0.0072 to 0.0122 under five seeds; printed 0.012). It passes both 0.05 and 0.025. Over it theta is +0.05 dB on valid and +0.98 dB on invalid trials.',E)
o('fig4b-encoding-theta-nonsocial-higher-valid',R,'One cluster, 3.60 to 3.70 s, 8 electrodes, P = 0.0432 (0.0432 to 0.0476 under five seeds; printed 0.044). It is below 0.05 and not below 0.025. Over it theta is +0.38 dB on valid and -0.30 dB on invalid trials, so it is not an increase on invalid ones. Without a minimum of neighbours P is 0.068. '+QA,E+[AS],assumed=True)
o('encoding-theta-interaction-all-electrodes',R,'Smallest cluster P 0.119 (0.117 to 0.127 under five seeds), in line with the printed P > 0.10.',E)
o('encoding-theta-topography',R,'The social cluster covers 8 time points and 40 electrodes, 25 of them outside the posterior list. The non-social cluster covers 3 time points and 8 electrodes (Pz, POz, O1, O2, PO3, PO4, PO7, Oz), all in the posterior list. It rests on the non-social cluster counting as significant. '+QA,E+[AS],assumed=True)
o('encoding-theta-interaction-occipital',R,"A cluster at 3.60 to 3.65 s has the validity effect higher for the non-social cue (+0.61 against -0.20 dB) under all three readings of the electrodes, (a) P = 0.0302 (0.0302 to 0.0360 under five seeds), (b) 0.0230 (0.0226 to 0.0248), (c) 0.0064 (0.0064 to 0.0082). Readings (b) and (c) pass 0.025 as well as 0.05. The script tests 19 posterior electrodes, not the legend's, and gives P = 0.0474 (0.0474 to 0.0542; printed 0.046).",E)
o('fig4c-encoding-alpha-social-lower-valid',R,'One cluster, 3.70 to 4.00 s, 54 electrodes, P = 0.0004 (0.0004 to 0.0014 under five seeds; printed 0.002). Over it alpha is -0.61 dB on valid and +0.16 dB on invalid trials, so on invalid trials it is not a decrease.',E)
o('fig4c-encoding-alpha-nonsocial-lower-valid',R,'One cluster, 3.70 to 3.95 s, 54 electrodes, P = 0.0004 (0.0002 to 0.0010 under five seeds; printed below 0.001). Over it alpha is -0.80 dB on valid and -0.05 dB on invalid trials.',E)
o('encoding-alpha-no-interaction',R,'Smallest cluster P 0.141 (0.141 to 0.199 under five seeds). No cluster is significant, but P is below the printed bound of 0.20.',E)
o('probe-no-validity-effect',R,'Smallest cluster P with the social cue 0.131 for alpha and 0.114 for theta (0.124 to 0.131 and 0.114 to 0.119 under five seeds). With the non-social cue no cluster forms in either band. Every trial has a value at every time in the window.',E)
V="Under the variant with time zero at 2.5 s, 500 ms before the cue shift, "
QE="Question for the paper's authors. What event was time zero in the ERP analysis?"
D=[CL,"Readings of P1 (correct trials; all clean trials) are both run and agree.","The ERP script is not deposited, so the supplement's text is followed (baseline 200 to 0 ms before the cue shift, shift at 3 s)."]
o('supp-edan-absent',Pa,'No laterality effect (p = 0.638 with correct trials, 0.470 with all) and no interaction (p = 0.133 and 0.107), so no EDAN. Cue type has a large effect that the paper does not report (F(1,46) = 62.6 and 65.2, p < 1e-9), stick -1.66 against gaze +0.64 uV. '+V+'the cue type effect shrinks to F = 6.2 and 3.6 (printed 2.0). '+QE,D)
o('supp-adan-cue-type',N,'The effect is significant in the opposite direction, gaze above stick (F(1,46) = 15.6, p = 0.0003 with correct trials; 14.9, p = 0.0004 with all). '+V+'stick is above gaze, 0.504 against -0.036 uV (F = 9.9) and 0.443 against 0.007 uV (F = 10.9; printed 10.8), and the posterior waveforms have their peak and trough where Supplementary Figure 5 has them. The supplement probably used such a time zero, so this is not evidence against the data. '+QE,D,measured=[-0.0241,0.4478])
o('supp-adan-laterality-reversed',N,'The effect is significant in the opposite direction, ipsilateral above contralateral (F(1,46) = 73.5 with correct trials, 67.9 with all, p < 1e-9), which is the direction of an ADAN. '+V+'contralateral is above ipsilateral, 0.777 against -0.308 uV (F = 25.1) and 0.748 against -0.299 uV (F = 34.2), as printed in direction (F = 63.7). The cue direction is the cued side as the participant sees it; it follows from the item side and validity in the tables, and the raw signals of eight participants agree. These electrodes also pick up eye position, and in this window the filter leak listed in the findings. '+QE,D,measured=[-0.9335,1.3572])
o('supp-adan-no-interaction',R,'F(1,46) = 0.559, p = 0.458 with correct trials; F = 0.479, p = 0.492 with all. '+V+'the interaction is significant (F = 4.69, p = 0.036 and F = 4.97, p = 0.031), unlike the printed F = 2.773. '+QE,D)
o('table1-avatars-humanlike',R,'All six means equal the printed ones to two decimals. Avatars are higher on each scale with p < 0.001 under (a), paired over 61 raters (t = 11.8, 9.9, 8.0), and (b), all single ratings.',None,measured=[5.041,2.161,4.997,2.552,5.218,3.246])
import sys
order=[c['id'] for c in yaml.safe_load(open('claims/gregory-2021.yaml'))['claims']]
assert sorted(order)==sorted(x['claim'] for x in O),set(order)^{x['claim'] for x in O}
O.sort(key=lambda x:order.index(x['claim']))
F=[]
def f(kind,st,**k): F.append({'kind':kind,**k,'statement':' '.join(st.split())})
fd=lambda t:{'notebook':NB,'output':'finding-'+t}
f('other',"The cleaned epochs (data_ica.mat) differ between valid and invalid trials before the items appear at 3.5 s, when validity could not be known. At 3.3 to 3.5 s the left minus right frontal signal, signed toward the cued side, is 0.23 uV on valid and 4.19 uV on invalid trials (47 participants, p = 7e-07). In the raw recordings of eight participants the two are alike until 3.5 s, and applying the scripts' two-pass 0.5 to 36 Hz filter creates the difference in all eight. It spreads the large deflection at item onset, probably an eye movement, back in time. Analyses of the cue period in these epochs, such as ERPs or decoding, are affected; the raw recordings are not.",about='data',severity='major',**fd('filter-leak'))
f('metadata_error',"In seven participants (sub-11, 20, 32, 33, 34, 45, 48) the first main trial of the stick block has condition code 1 in the cleaned epochs' trialinfo, where the behaviour table gives another code. In three of them (sub-20, 32, 48) the validity is wrong too. The other 10,392 of 10,399 EEG trials agree with the behaviour in condition and in both answers.",severity='minor',**fd('first-stick-trial'))
f('data_missing',"Three participants lack the last trials of one block in the EEG, and no file says so. sub-02 has 84 of 112 stick trials and sub-07 has 64 of 112 avatar trials, because the raw recordings hold no more. sub-36 has 59 of 112 stick trials after cleaning, though its raw recording has them all.",severity='minor',**fd('missing-trials'))
f('data_missing',"sub-08 and sub-47 have behaviour and no EEG. The README does not mention it.",severity='minor',**fd('no-eeg'))
f('format_error',"The DataFile named in each of the 47 raw BrainVision headers is the original recording's name (for example Sam_P101_2019-11-11_14-40-57.eeg), not the name of the file in the dataset, so readers that follow the header do not find the data. There are also no BIDS events files; the events are only in the .vmrk markers and in trialinfo.",severity='minor',**fd('raw-format'))
f('metadata_insufficient',"In the collated behaviour table the location accuracies and the stick status accuracies are rounded to two decimals, and the avatar status accuracies are not. The data dictionary does not say so. The printed ANOVA values come from the rounded table; the trial tables give slightly different ones (interaction in location accuracy F = 8.68, not 8.96).",severity='minor',**fd('rounded-table'))
f('selection_undocumented',"The Methods say that trials with large artefacts were removed, leaving 221 per participant on average. In the deposited cleaned data 44 of 47 participants keep all 224 trials, and the average of 221 comes from the three with missing ends of blocks. Some kept trials have a standard deviation of over 100 uV (sub-03, sub-20).",about='paper')
f('methods_unavailable',"The script of the supplement's ERP analysis is not deposited, and the ERP data the supplement says are on OSF (s9xmu) are not in its file list. With time zero at the cue shift (3 s after cue onset) the ADAN effects of cue type and laterality have the opposite sign to the printed ones. With time zero at 2.5 s they have the printed sign, and the largest posterior peak falls near 1500 ms, as in Supplementary Figure 5, not near 1000 ms. For the authors, what event was time zero in the ERP analysis?")
f('methods_unavailable',"The paper calls its cluster tests two-tailed and does not say how P was corrected. The printed values match the uncorrected P of one tail (0.023, 0.012 and 0.044 against 0.021, 0.012 and 0.043 here). Held against 0.025 per tail, the non-social theta effect at encoding would not be significant. For the authors, are the printed P values those of one tail, held against 0.05?")
f('methods_unavailable',"The supplement does not say how each participant's reaction times were summarised. The medians of correct trials give the printed means within 0.003 s, and the means of correct trials are 0.15 to 0.21 s higher. For the authors, were medians used?")
f('code_mismatch',"The deposited script disagrees with the paper in two places. It sets cfg.alpha = 0.025 for the cluster tests, where the paper gives a critical alpha of 0.05 and reports P = 0.044 as significant. For the post hoc occipital test it uses 19 posterior electrodes, where the text says the electrodes of the significant clusters listed in the Figure 4 legend. The script's electrodes give P = 0.047, close to the printed 0.046; the legend's give 0.006 to 0.030.")
f('paper_inconsistency',"Two printed statistics disagree with their own P values. For location accuracy with the social cue, t(48) = 1.102 is printed with P = 0.315, and the authors' table gives t = 1.015 with that P. For the status interaction, F(1,48) = 0.142 is printed with P = 0.798, and has P = 0.708.")
rec={'schema_version':3,'id':'gregory-2021-01','datasets':[{'archive':'openneuro','id':'ds003702','version':'1.0.2','doi':'10.18112/openneuro.ds003702.v1.0.2','relation':'primary'}],
'paper':'doi:10.1093/scan/nsab123','date':'2026-12-30','entry':'gregory-2021',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52689851026'}},
'inputs':[{'what':'Accuracies of Experiment 2 per participant, ProcessedData_TablestudyOnline.csv (OSF project s9xmu, version 1, SHA-256 starting 82246264ca20).','source':'https://osf.io/g87vm/'},
{'what':'Godspeed ratings of the avatars and the robot, DataCollatedAvatarRatings_Godspeed.csv (OSF project h89tz, version 1, SHA-256 starting 08303efea6c2), with the items of each scale from ReadMeData.txt beside it.','source':'https://osf.io/8e6dw/'}],
'outcomes':O,'findings':F}
class D_(yaml.SafeDumper): pass
import datetime
rec['date']=datetime.date(2026,12,30)
open('attempts/gregory-2021-01.yaml','w').write(yaml.dump(rec,Dumper=D_,sort_keys=False,width=100,allow_unicode=True))
import collections;print(collections.Counter(x['outcome'] for x in O),len(O),len(F))
PY
python3 $TMPDIR/rec.py; python tools/entry.py check entries/gregory-2021 2>&1 | tail -15; grep -n -i "\brather\b\|—\|–" entries/gregory-2021/* attempts/gregory-2021-01.yaml | cut -c1-160 | head
```

```
pass  reproduce_gregory_2021.ipynb  (277 s)

real	4m43.309s
user	7m54.386s
sys	1m30.926s
Neighbours per channel: 0 to 8 ; symmetric: True ; channels with none in the authors' file, which no cluster can hold: ['PO5', 'PO6']
  98 trial tables; SHA-256 of their ids joined in name order: 1eec307dd2a6fc32
   invalid minus valid at 3.3 to 3.5 s, per participant: [-5, -8, 0, -7, 2, 3, -5, 3]
   invalid minus valid at 3.3 to 3.5 s, per participant: [20, 20, 28, 61, 26, 31, 50, 37]
cue type     0.9594  48.0  0.3322  0.0196   -0.0102
     + P = 0.0432, 8 electrodes, 3.60 to 3.70 s (3 times); mean over the cluster valid +0.38 dB, invalid -0.30 dB
non-social: P = 0.0432; 3 time points, 8 electrodes: Pz POz O1 O2 PO3 PO4 PO7 Oz
ADAN, correct trials, time zero 3.0 s: stick -0.0241, gaze +0.4478, ipsilateral +1.3572, contralateral -0.9335 uV
time zero 3.0 s, gaze: largest posterior peak 3.9 uV at 994 ms; lowest point before 4.0 s -0.6 uV at 60 ms
time zero 3.0 s, stick: largest posterior peak 3.4 uV at 1002 ms; lowest point before 4.0 s -2.0 uV at 274 ms
time zero 2.5 s, gaze: largest posterior peak 3.0 uV at 1494 ms; lowest point before 4.0 s -1.5 uV at 560 ms
time zero 2.5 s, stick: largest posterior peak 2.2 uV at 1502 ms; lowest point before 4.0 s -3.1 uV at 774 ms
```

```
Counter({'reproduced': 24, 'partially_reproduced': 4, 'not_reproduced': 2}) 30 12
0 error(s)
grep: entries/gregory-2021/__pycache__: Is a directory
```

**Agent calls Bash**

```bash
cd entries/gregory-2021; python3 - <<'E'
s=open('vrwm.py').read()
a='''# ---------------------------------------------------------------- one participant's EEG
'''
assert s.count(a)==1
s=s.replace(a,'''def with_po5_po6(neighbours: np.ndarray, labels: list[str]) -> np.ndarray:
    """The matrix with links added for PO5 and PO6, which the authors' file leaves out (a variant).
    A standard choice: the channels next to them in the 10-10 layout."""
    out = neighbours.copy()
    index = {c: i for i, c in enumerate(labels)}
    for channel, near in (("PO5", "P5 P3 PO7 PO3 O1"), ("PO6", "P6 P4 PO8 PO4 O2")):
        for other in near.split():
            if channel in index and other in index:
                out[index[channel], index[other]] = out[index[other], index[channel]] = True
    return out


'''+a)
open('vrwm.py','w').write(s)
E
cd $TMPDIR; cat > po.py <<'E'
import sys,pickle,zlib,numpy as np;sys.path.insert(0,'entries/gregory-2021')
import vrwm as v
P=pickle.load(open('people.pkl','rb'));F=v.list_files();L=P[0]['labels'];N0=v.neighbour_matrix(F,L);N=v.with_po5_po6(N0,L)
W=lambda b,c,val,w:v.band_power(P,b,c,val)[:,:,v.window(*w)]
def go(c,A,B,ch=None,k=0):
  n=N
  if ch: ix=[L.index(x) for x in ch];A,B=A[:,ix],B[:,ix];n=N[np.ix_(ix,ix)]
  R=[v.cluster_test(A,B,n,zlib.crc32(f'gregory-2021/{c}'.encode())+k+j) for j in(0,1000,2000,3000,4000)];q=R[0]['clusters'][:1];print(c,k,'neg',[round(float(v.smallest(r,-1)),4) for r in R],'pos',[round(float(v.smallest(r,1)),4) for r in R],[[(ch or L)[i] for i in x['mask'].any(1).nonzero()[0]] for x in q] if 'non' in c or 'occ' in c else '')
s=(2.5,3.5);e=(3.5,4)
for b,c in(('theta','fig4a-cue-shift-theta-lower-social'),('alpha','cue-shift-alpha-no-difference')):
  for j in('pooled','mean'): go(c,W(b,'avatar',j,s),W(b,'stick',j,s))
for i,b in enumerate(('alpha','theta')): go('eye-contact-no-difference',W(b,'avatar','pooled',(1.5,2.5)),W(b,'stick','pooled',(1.5,2.5)),k=i)
for b,c,n in(('theta','avatar','fig4b-encoding-theta-social-lower-valid'),('theta','stick','fig4b-encoding-theta-nonsocial-higher-valid'),('alpha','avatar','fig4c-encoding-alpha-social-lower-valid'),('alpha','stick','fig4c-encoding-alpha-nonsocial-lower-valid')): go(n,W(b,c,'valid',e),W(b,c,'invalid',e))
D={(b,c):W(b,c,'valid',e)-W(b,c,'invalid',e) for b in v.BANDS for c in('avatar','stick')}
go('encoding-theta-interaction-all-electrodes',D['theta','avatar'],D['theta','stick']);go('encoding-alpha-no-interaction',D['alpha','avatar'],D['alpha','stick'])
for S in([c for c in L if c in v.SOCIAL_CLUSTER+v.NONSOCIAL_CLUSTER],v.NONSOCIAL_CLUSTER,['Pz','POz','PO3','Oz'],v.SCRIPT_OCCIPITAL): go('encoding-theta-interaction-occipital',D['theta','avatar'],D['theta','stick'],ch=S)
k=0
for c in('avatar','stick'):
  for b in('alpha','theta'): go('probe-no-validity-effect',W(b,c,'valid',(5,6)),W(b,c,'invalid',(5,6)),k=k);k+=1
E
v/bin/python po.py; date -u
```

```
fig4a-cue-shift-theta-lower-social 0 neg [0.0208, 0.0222, 0.0218, 0.0206, 0.02] pos [0.2639, 0.2545, 0.2561, 0.2651, 0.2629] 
fig4a-cue-shift-theta-lower-social 0 neg [0.0216, 0.023, 0.0218, 0.0194, 0.0212] pos [0.075, 0.0718, 0.0686, 0.076, 0.0884] 
cue-shift-alpha-no-difference 0 neg [0.0778, 0.0802, 0.0806, 0.0778, 0.078] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
cue-shift-alpha-no-difference 0 neg [0.0682, 0.067, 0.0676, 0.0656, 0.0652] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
eye-contact-no-difference 0 neg [0.215, 0.225, 0.2128, 0.224, 0.2118] pos [0.1166, 0.1142, 0.1184, 0.1162, 0.1184] 
eye-contact-no-difference 1 neg [1.0, 1.0, 1.0, 1.0, 1.0] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
fig4b-encoding-theta-social-lower-valid 0 neg [0.0124, 0.0076, 0.0088, 0.011, 0.0102] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
fig4b-encoding-theta-nonsocial-higher-valid 0 neg [0.0964, 0.0992, 0.099, 0.0972, 0.0934] pos [0.0298, 0.0312, 0.0312, 0.0306, 0.031] [['Pz', 'POz', 'O1', 'O2', 'P6', 'PO5', 'PO3', 'PO4', 'PO6', 'PO7', 'Oz']]
fig4c-encoding-alpha-social-lower-valid 0 neg [0.0004, 0.0006, 0.0008, 0.0012, 0.001] pos [0.174, 0.214, 0.2236, 0.1696, 0.1672] 
fig4c-encoding-alpha-nonsocial-lower-valid 0 neg [0.0004, 0.0004, 0.001, 0.0002, 0.0008] pos [0.1676, 0.1756, 0.17, 0.1744, 0.1672] [['Fp1', 'Fpz', 'Fp2', 'F7', 'F3', 'Fz', 'F4', 'FC5', 'FC1', 'FC2', 'FC6', 'T7', 'C3', 'Cz', 'T8', 'CP5', 'CP1', 'CP2', 'CP6', 'P7', 'P3', 'Pz', 'P4', 'P8', 'POz', 'O1', 'O2', 'AF7', 'AF3', 'AF4', 'AF8', 'F5', 'F1', 'F2', 'FC3', 'FCz', 'C5', 'C1', 'C2', 'CP3', 'CP4', 'P5', 'P1', 'P2', 'P6', 'PO5', 'PO3', 'PO4', 'PO6', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'Oz']]
encoding-theta-interaction-all-electrodes 0 neg [0.1196, 0.1144, 0.1142, 0.1306, 0.1198] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
encoding-alpha-no-interaction 0 neg [0.1098, 0.14, 0.114, 0.1156, 0.1166] pos [1.0, 1.0, 1.0, 1.0, 1.0] 
encoding-theta-interaction-occipital 0 neg [0.0324, 0.035, 0.0366, 0.0352, 0.0392] pos [1.0, 1.0, 1.0, 1.0, 1.0] [['Pz', 'POz', 'O1', 'PO5', 'PO3', 
[... 9 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**
   I am the *author* of a reproduction attempt in the reproduction registry (repo in ` branch `attempt/gregory-2021`). Follow `docs/protocol.md` (version `pilot-20`) exactly. Target: Gregory et al. 2021, doi:10.1093/scan/nsab123, on OPENNEURO:ds003702 snapshot 1.0.2. Do Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. Do not verify own work. Do not commit or push (the workflow commits). Claims file `claims/gregory-2021.yaml` binds (do not change statements, expected values, criteria).
   The **final message** must be a concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, the assumptions made and questions for the paper's authors, questions asked of a reader (none); (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.

2. **Key Technical Concepts**
   Authors' cleaned FieldTrip epochs (`data_ica.mat`, MATLAB v5, 47 participants, 61 channels, no CPz); Python port of FieldTrip 20191028 wavelets and cluster permutation test (minnbchan 2, nonparametric_common threshold, maxsum, 5000 permutations, authors' neighbours.mat); dB baseline -0.5 to -0.1 s; one-tail P held against 0.05 vs 0.025; ERP time zero 3.0 s vs 2.5 s; two-pass 0.5 Hz high-pass leak; seeds `zlib.crc32(b"gregory-2021/<claim>")` +0/1000/2000/3000/4000; OSF inputs pinned by SHA-256 prefix.

3. **Files and Code Sections** (all created by me; nothing I did not create was changed)
   - `entries/gregory-2021/vrwm.py`: helper (listing/reading snapshot with checksum checks, EEG loading, wavelets, cluster_test, anova_2x2, erp_means, erp_wave, read_markers, read_osf, raw_lateral).
   - `entries/gregory-2021/reproduce_gregory_2021.ipynb`: generated by `$TMPDIR/build.py` from `$TMPDIR/nb1.py` (`cd /tmp/claude-1001 && v/bin/python build.py nb1.py`). Edit nb1.py, rebuild, re-run.
   - `entries/gregory-2021/entry.yaml` (runtime_minutes 7), `requirements.in` (matplotlib numba numpy pandas requests scipy), `requirements.lock.txt` (Python 3.13), `README.md`.
   - `attempts/gregory-2021-01.yaml`: generated by `$TMPDIR/rec.py` (run from repo root with python3); 30 outcomes, 12 findings.
   - `executed/gregory-2021/`: executed copy from the latest full run (git-ignored).
   - `entries/gregory-2021/__pycache__` exists from my dev runs (mine; can be removed). Scratch in `/tmp/claude-1001` (people*.pkl, scripts, docx images, FieldTrip sources).

4. **Errors and fixes**
   - Early big outputs were truncated and re-read in parts; relative paths failed once after a `cd` into the entry; both harmless.
   - ERP window extended from (2.5, 5.5) to (2.2, 5.6) s to test the 2.5 s time zero; ERP cells later extended with validity.
   - Several numbers in the notebook's conclusions were corrected after the first full run (status means, RT offsets, theta ranges, etc.), and the notebook was re-run.
   - No user corrections were received. System reminders asked to make slow commands finish sooner, running independent parts in parallel, without skipping checks or overloading the machine.

5. **Problem Solving: checks run and what they showed**
   - Wavelet port vs independent FFT version of FieldTrip's algorithm: agrees to about 1e-14 (3, 7, 12 Hz).
   - `entry.py lock`: ok. `entry.py run` first run: pass, 271 s. `entry.py check`: 0 errors. After text/figure/helper-print edits, second `entry.py run`: **pass, 277 s**. `entry.py check` after README and attempt record were written: **0 errors**. Grep for "rather", em/en dashes in entry files and record: no hits (only a notice that `__pycache__` is a directory).
   - The three figures of the first run were looked at (two long titles nearly touched, shortened; colours changed to palette slots #257de0/#f47230); the second run's figures were not looked at.
   - The second run's outputs were only spot-checked by grep (key lines unchanged). It showed PO5 and PO6 have no neighbours in the authors' neighbours.mat, so no cluster can hold them, although the Figure 4 legend lists PO5 and PO6 in the non-social cluster. **This is printed in the notebook but not yet mentioned in the notebook text or the attempt record's findings.**
   - Data checks: 49 behaviour/47 EEG; 56 trials per cell; timeline 3.5/4.0/5.0 s; average reference ok; 47 distinct recordings; trials mean 221.3 (paper 221); components mean 11.3, 2 to 23 (44 files); EEG and behaviour agree in 10,392 of 10,399 trials; response times within 1.6 ms median; 1.0.1 and 1.0.2 differ only in CHANGES, README, dataset_description and two added code files.

   **Outcomes (24 reproduced, 4 partial, 2 not reproduced, 0 blocked):**
   - Reproduced: 5 location and 3 status accuracy claims (collated table gives printed ANOVA values exactly); both Experiment 2 claims (F = 33.33, 2.612, 2.666); avatar ratings; fig4a cue-shift theta (P 0.021, printed 0.023); cue-shift alpha absence (0.083); eye contact (0.111); encoding theta social (0.012, printed 0.012); encoding theta non-social (0.043, printed 0.044; `assumed`); theta interaction all electrodes (0.119); topography (`assumed`); occipital interaction (0.030/0.023/0.006; script's 19 electrodes 0.047, printed 0.046); alpha social (0.0004), non-social (0.0004), no interaction (0.141); probe (0.114); ADAN no interaction (p 0.458/0.492).
   - Partial: supp-location-rt and supp-status-rt (no effects, but means 0.15 to 0.21 s too high; medians match within 0.003 s); fig3 (anterior theta averages -0.03/-0.06 dB); supp-edan-absent (no lateral effect, but cue type F = 62.6/65.2).
   - Not reproduced: supp-adan-cue-type and supp-adan-laterality-reversed (both opposite sign with time zero at 3 s; printed directions and waveform timing appear with time zero at 2.5 s, not an exact match).
   - No outcome is seed_sensitive.

   **Assumption:** P of one tail held against 0.05 (Methods "critical alpha = P < 0.05", paper's P = 0.044 significant; script sets 0.025).
   **Questions for the paper's authors:** ERP time zero event; are cluster P values one-tail held against 0.05; were RT medians used. **Reader questions:** none.
   **Findings (12):** data: filter leak makes valid/invalid differ before items appear (major); first stick trial miscoded in 7 participants, validity wrong in 3 (minor); missing block ends in sub-02, 07 (raw stops early), 36 (removed in cleaning) (minor); sub-08, 47 no EEG (minor); raw .vhdr DataFile names wrong in all 47 and no events files (minor); collated table rounding (minor). Paper: artefact removal affects only 3 participants (selection_undocumented); three methods_unavailable (ERP script/time zero and ERP data not on OSF; tail of P; RT summary); code_mismatch (alpha 0.025, occipital electrode list); paper_inconsistency (t = 1.102/P = 0.315; F = 0.142/P = 0.798).

   **Protocol points noted for the report:** (1) task says start from `*_events.tsv`, the dataset has none, used .vmrk/trialinfo/behaviour CSVs; (2) RT criterion fixes reading (a) as deciding although data show the paper used medians, so outcome is partial by the letter, no rule for this case; (3) script's alpha 0.025 vs Methods 0.05: followed Methods-first order and marked assumed; (4) claims file says OSF holds ERP data, following the supplement, but its file list has none; (5) OSF is not covered as an input source with DOI/commit, pinned by file id, version and SHA-256; (6) not_reproduced ERP outcomes stand though a variant with a different time zero explains them, protocol has no category for that; (7) figure 3 criterion's window mean vs "increase at 3.5 s"; (8) no `gh`/five-seed guidance for how to handle claims with several tests: used seed offset k = 0..3 per test; (9) README/design.md and pilot-notes instructions fine.

6. **All user messages**
   - The initial task message (author role; full instructions). Key constraints, verbatim or near verbatim:
     - "do not read docs/pilot-notes.md or other attempts"
     - "do not change a claim's statement, expected values or criterion"
     - Read the snapshot "anonymously"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
     - "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
     - Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol version from docs/protocol.md; runner GitHub Actions, url https://github.com/encorescience/encore-registry/actions/runs/52689851026; date 2026-12-30.
     - "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
     - "never choose a claim's method silently"; "Ask a reader only when you believe the claims file misreads the paper."
     - "Run every command in the foreground and wait for it to finish"; time long commands on a subset first.
     - Time: run started 06:06 UTC, stopped at 11:06 UTC; at 10:21 UTC stop analysing and finish. Check `date -u`.
   - A user-role turn carrying the dataviz skill's text (loaded by my Skill call), not a new request.
   - System-level constraints: sandbox stays on by default, stay within provided access, use `$TMPDIR` for temp files, treat user/project information as private and do not send it to outside services.

7. **Pending Tasks**
   - Note: the header of nb1.py uses bold "**Paper.**", "**Dataset.**" etc. and other bold paragraph openers, while the user asked for no bold except "**Result: ...**"; remove these bolds.
   - Optionally add PO5/PO6 lacking neighbours to the notebook text and a finding (minor, or code_mismatch with the Figure 4 legend).
   - Any notebook edit needs a rebuild and a fresh `entry.py all`.
   - Run `python tools/entry.py handover entries/gregory-2021` (not yet run).
   - Final report.

8. **Current Work**
   The second full run passed and the README and attempt record were just written, with `check` at 0 errors. Time was about 06:55 to 07:00 UTC (last clock reading 06:44:59, before two runs of under 5 minutes each).

9. **Optional Next Step**
   Remove the non-Result bold from `/tmp/claude-1001/nb1.py`, add the PO5/PO6 note (and finding in rec.py), check rec.py's YAML for ": " in plain scalars, rebuild, run `python tools/entry.py all entries/gregory-2021`, confirm outputs, then the user's step: "then run `python tools/entry.py handover entries/<name>` (step 6)", remove `entries/gregory-2021/__pycache__`, and give the final report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20643b61-8e9f-48e3-8173-f063c828a45c.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The added PO5/PO6 links don't change any verdict, but they do move one variant: the script's 19-electrode list goes from 0.047 to about 0.056. I'll add this to the notebook as a variant.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; wc -l nb1.py; grep -n '\*\*' nb1.py | grep -v '\*\*Result' | cut -c1-220; echo ----; grep -n 'neighbour\|PO5\|PO6\|0\.047\|SCRIPT_OCC' nb1.py | cut -c1-300; echo ----; grep -n 'neighbour\|0\.047\|PO5' rec.py entries/gregory-2021/README.md | cut -c1-400
```

```
Wed Dec 30 06:56:53 UTC 2026
616 nb1.py
4:**Paper.** Gregory SEA, Wang H, Kessler K (2021). EEG alpha and theta signatures of socially and non-socially cued
9:**Dataset.** [OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2
14:**What it holds.** Raw EEG and the authors' own cleaned EEG epochs of 47 participants, the authors' MATLAB scripts, and the
20:**What stays open.** The tail of the cluster P (E4). The script sets `cfg.alpha = 0.025` with no correction of P, and plots
26:**Outside inputs.** For three claims the paper deposited the data on OSF: `ProcessedData_TablestudyOnline.csv`
177:**Cue direction, and what the band-pass filter does before the items appear.** The ERP claims need the cued side as the
332:def power(band, cue, validity, span, **k):
333:    return vrwm.band_power(people, band, cue, validity, **k)[:, :, vrwm.window(*span)]
359:            r = vrwm.cluster_test(a, b, near, seeds(claim, k)[0], **kw)
375:            print(f"{band:5s} {cue:6s} {name:9s} mean 3.5 to 4 s {m.mean():+.3f} dB (s.e. {m.std(ddof=1) / len(m)**0.5:.3f}, {int((m > 0).sum())} of {len(m)} above 0); "
555:    print(f"  {zero:.1f} s: {np.sqrt(np.mean([(m[w] - target[w])**2 for w in target])):.3f}   " + ", ".join(f"{w} {v:+.2f}" for w, v in m.items()))
572:claim is reproduced.** With time zero at the cue shift (3 s), both readings agree. EDAN: no laterality effect (p = 0.64 and 0.47) and no
608:**Differences from the paper's method.** The EEG claims start from the authors' cleaned epochs, not from the raw recordings. The
611:**About the dataset.** It is complete enough to repeat nearly every test, with P values close to the printed ones. Problems found:
----
11:differs from 1.0.1 in `CHANGES`, `README`, `dataset_description.json` and two added files, `code/neighbours.mat` and
16:Reader, step 2): the authors' cleaned data are used (E1); CPz is not among their 61 channels; clusters need two neighbouring
17:channels, with the neighbours in `neig
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat rec.py | cut -c1-900
```

```
import yaml,textwrap
NB='reproduce_gregory_2021.ipynb'
O=[]
def o(c,out,notes,dev=None,**k):
    d={'claim':c,'outcome':out,'notebook':NB,'output':'claim:'+c}; d.update(k); d['notes']=' '.join(notes.split())
    if dev: d['deviations']=[' '.join(x.split()) for x in dev]
    O.append(d)
R,Pa,N='reproduced','partially_reproduced','not_reproduced'
RAW="Accuracies are computed from the trial tables. The authors' collated table, rounded to two decimals, is shown beside them."
o('fig2a-location-no-cue-type-effect',R,'F(1,48) = 0.959, p = 0.332, as printed. Social minus non-social is -0.010.',[RAW],measured=[0.8932,0.9034])
o('fig2a-location-no-validity-effect',R,'F(1,48) = 0.436, p = 0.512; the collated table gives the printed F = 0.398, p = 0.531. Valid minus invalid is -0.004.',[RAW],measured=[0.8965,0.9001])
o('fig2a-location-interaction',R,'F(1,48) = 8.68, p = 0.0050; valid minus invalid is +0.0066 with the social and -0.0138 with the non-social cue. The collated table gives the printed F = 8.958, p = 0.004.',[RAW])
o('fig2a-location-social-no-validity-effect',R,'t(48) = 0.945, p = 0.349, difference 0.0066. The collated table gives t = 1.015, p = 0.315, so the printed P is right and the printed t = 1.102 is a slip.',[RAW],measured=[0.8965,0.8899])
o('fig2a-location-nonsocial-worse-valid',R,'t(48) = -2.287, p = 0.027, difference -0.0138. The collated table gives the printed t = -2.251, p = 0.029.',[RAW],measured=[0.8965,0.9103])
o('fig2b-status-no-cue-type-effect',R,'F(1,48) = 0.032, p = 0.859, difference -0.002. The collated table gives the printed F = 0.058, p = 0.811.',[RAW],measured=[0.6735,0.6753])
o('fig2b-status-better-valid',R,'F(1,48) = 5.96, p = 0.018. The collated table gives the printed F = 6.196, p = 0.016.',[RAW],measured=[0.6848,0.6640])
o('fig2b-status-no-interaction',R,'F(1,48) = 0.164, p = 0.687. The collated table gives the printed F = 0.142, whose p is 0.708, not the printed 0.798.',[RAW])
Q="Question for the paper's authors. Were reaction times sum
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'variant\|assum\|choice\|silent\|bold\|\*\*Result' docs/protocol.md | cut -c1-400; git status --short
```

```
25:comes from the paper. Where the paper leaves a method open, the choice made is
26:stated as an assumption, and the outcome is marked as resting on it.
62:and record the repository and commit read. Where the Methods leave a choice
64:follow the Methods for the main result and name the code's choice as a
65:variant. When more sources disagree (the Methods, the analysis code, the
128:     standard choice and say that it is one. If it could change the outcome
133:     adopts the reading the paper best supports, as an assumption, or blocks
134:     the claim as `methods_underspecified` when no choice is defensible
136:     choice the paper does not make is marked as resting on an assumption.
143:     not belong (show the cleaner test as a variant).
227:   assumption and also give results per session.
303:     procedure well enough to repeat it, and no choice has a defensible basis
331:     the detail, you may adopt the choice best supported by the paper, the
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
336:     on the choice can be seen. The outcome stands, marked as resting on the
337:     assumption.
338:   - Only when there is no defensible basis for a choice, so that any choice
342:     so that they can confirm or correct the choice: state it in the claim's
344:     differ, and what was assumed), and add a `methods_unavailable` finding
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,70p nb1.py; echo =======; sed -n 100,112p nb1.py; echo ======; sed -n 172,182p nb1.py; echo =====; sed -n 325,372p nb1.py; echo =====; sed -n 385,535p nb1.py
```

```
md('''
# Reproducing Gregory et al. (2021) from OpenNeuro ds003702

**Paper.** Gregory SEA, Wang H, Kessler K (2021). EEG alpha and theta signatures of socially and non-socially cued
working memory in virtual reality. *Social Cognitive and Affective Neuroscience*.
[doi:10.1093/scan/nsab123](https://doi.org/10.1093/scan/nsab123). The claims file was written from the version of record
in PubMed Central (PMC9164206) and its supplement.

**Dataset.** [OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2
(doi:10.18112/openneuro.ds003702.v1.0.2). The paper names the dataset and no version. 1.0.2 is the newest snapshot. It
differs from 1.0.1 in `CHANGES`, `README`, `dataset_description.json` and two added files, `code/neighbours.mat` and
`code/layout_64WG.mat`; the first of these is needed for the cluster tests. No recording or behavioural file changed.

**What it holds.** Raw EEG and the authors' own cleaned EEG epochs of 47 participants, the authors' MATLAB scripts, and the
behaviour of 49 participants. The scripts settle most of what the claims file lists as open, and are followed (protocol,
Reader, step 2): the authors' cleaned data are used (E1); CPz is not among their 61 channels; clusters need two neighbouring
channels, with the neighbours in `neighbours.mat` (E4); the cluster-forming threshold is "nonparametric_common"; all trials of
a cue type are averaged together for the cue contrasts; all 47 participants enter the tests (E6).

**What stays open.** The tail of the cluster P (E4). The script sets `cfg.alpha = 0.025` with no correction of P, and plots
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 565,616p nb1.py; grep -n 'SOCIAL_CLUSTER\|POSTERIOR\|def smallest\|def cluster_test' -A6 entries/gregory-2021/vrwm.py | head -60; sed -n '/encoding-theta-topography/,/id:/p' claims/gregory-2021.yaml
```

```
ax.axhline(0, color="#898781", lw=0.8); ax.set_title(f"posterior electrodes, time zero at {zero} s", loc="left"); ax.set_xlabel("time (ms)")
axes[0].set_ylabel("amplitude (uV)"); axes[0].legend(); plt.tight_layout(); plt.show()
print(f"plotted range {low:.2f} to {high:.2f} uV, all inside the axes")
print("Supplementary Figure 5, read by eye: the largest peak is near 1500 ms after its 'cue shift starts', and the stick trough near 780 ms.")
''')
md('''
**Result: the EDAN claim is partially reproduced, the ADAN cue type and laterality claims are not reproduced, and the ADAN interaction
claim is reproduced.** With time zero at the cue shift (3 s), both readings agree. EDAN: no laterality effect (p = 0.64 and 0.47) and no
interaction (p = 0.13 and 0.11), so no EDAN, but a large effect of cue type (F = 62.6 and 65.2). ADAN: gaze is more positive
than stick (0.45 against -0.02 uV with correct trials), and ipsilateral more positive than contralateral (1.36 against -0.93 uV),
each the reverse of the printed result. The interaction is absent (p = 0.46 and 0.49).

With time zero at 2.5 s the directions are the printed ones: stick above gaze (F = 9.9 and 10.9, printed 10.8) and contralateral above
ipsilateral. The four means come close to the printed ones only for time zero near 2.4 to 2.5 s, and the largest posterior peak
falls near 1500 ms and the stick trough near 780 ms, where Supplementary Figure 5 has them, against 1000 and 280 ms with time zero at 3 s. The supplement's ERP was
probably cut with a time zero about 500 ms before the cue shift. The match is not exact (laterality F = 34 against 63.7, and the
interaction is significant), and no ERP script is deposited, so this is not settled. In either case the lateral
frontal signal in this window also holds eye position and the filter's leak shown in the data check.
''')
md('''
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > edit.py <<'E'
import re
s=open('nb1.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
for a,b in (("**Paper.** ","Paper: "),("**Dataset.** ","Dataset: "),("**What it holds.** Raw","What it holds: raw"),("**What stays open.** The tail","What stays open: the tail"),
 ("**Outside inputs.** For","Outside inputs: for"),("**Cue direction, and what the band-pass filter does before the items appear.** The","### Cue direction, and what the band-pass filter does before the items appear\n\nThe"),
 ("**Differences from the paper's method.** The","### Differences from the paper's method\n\nThe"),("**About the dataset.** It","### About the dataset\n\nIt")): r(a,b)
r('''            print(f"     variant, {text}: negative {vrwm.smallest(r, -1):.4f}, positive {vrwm.smallest(r, 1):.4f}")
''','''            print(f"     variant, {text}: negative {vrwm.smallest(r, -1):.4f}, positive {vrwm.smallest(r, 1):.4f}")
        r = vrwm.cluster_test(a, b, vrwm.with_po5_po6(near, chan), seeds(claim, k)[0])
        print(f"     variant, PO5 and PO6 given neighbours: negative {vrwm.smallest(r, -1):.4f}, positive {vrwm.smallest(r, 1):.4f}")
        if r["clusters"]:
            print("       electrodes of its first cluster:", " ".join(chan[i] for i in np.flatnonzero(r["clusters"][0]["mask"].any(1))))
''')
r('''Morlet power of the authors' cleaned epochs, trials with a correct location answer, decibel change from -0.5 to -0.1 s.
''','''Morlet power of the authors' cleaned epochs, trials with a correct location answer, decibel change from -0.5 to -0.1 s.

PO5 and PO6 have no neighbours in the authors' `neighbours.mat`, so with a minimum of two neighbours no cluster can hold them.
The Figure 4 legend lists both in the non-social theta cluster, so the paper's tests may have used another file. The main results
follow the deposited file. A variant links each to the five channels around it in the 10-10 layout, a standard choice (PO5 to P5,
P3, PO7, PO3 and O1; PO6 to P6, P4, PO8, PO4 and O2).
''')
r('''script's minimum of two neighbours: without it P is 0.068.
''','''script's minimum of two neighbours: without it P is 0.068. With PO5 and PO6 given neighbours, both join the cluster, as in the
Figure 4 legend, and P is 0.030.
''')
r('''P = 0.047 (0.047 to 0.054), close to the printed 0.046.
''','''P = 0.047 (0.047 to 0.054), close to the printed 0.046. With PO5 and PO6 given neighbours the three readings stay below 0.05
(P = 0.032, 0.025 and 0.006), and the script's 19 electrodes give 0.056, no longer below it.
''')
r('''that are not in the dataset; and the collated accuracies are rounded.
''','''that are not in the dataset; the collated accuracies are rounded; and the neighbours file leaves out PO5 and PO6.
''')
open('nb1.py','w').write(s)
s=open('rec.py').read()
r("Without a minimum of neighbours P is 0.068. '+QA","Without a minimum of neighbours P is 0.068, and with PO5 and PO6 given neighbours, which the authors\\' file leaves out, it is 0.030. '+QA")
r("(0.0474 to 0.0542; printed 0.046).\",E)","(0.0474 to 0.0542; printed 0.046). With PO5 and PO6 given neighbours, which the authors' file leaves out, the readings give 0.032, 0.025 and 0.006, and the script's electrodes 0.056.\",E)")
r("f('code_mismatch',\"The deposited script","f('metadata_error',\"PO5 and PO6 have no neighbours in code/neighbours.mat, so with the script's minimum of two neighbours no cluster can hold them. The Figure 4 legend lists both in the non-social theta cluster, so the paper's tests may have used another file. With links to the channels around them added, both join that cluster and its P goes from 0.043 to 0.030; no outcome changes.\",severity='minor',notebook=NB,output='sanity')\nf('code_mismatch',\"The deposited script")
open('rec.py','w').write(s)
E
python3 edit.py && v/bin/python build.py nb1.py && cd ~/work/encore-registry/encore-registry && python3 $TMPDIR/rec.py && rm -rf entries/gregory-2021/__pycache__ && python tools/entry.py all entries/gregory-2021 2>&1 | tail -30; date -u
```

```
Counter({'reproduced': 24, 'partially_reproduced': 4, 'not_reproduced': 2}) 30 13
Installed kernelspec registry-gregory-2021 in executed/gregory-2021/.venv/share/jupyter/kernels/registry-gregory-2021
0 error(s)
pass  reproduce_gregory_2021.ipynb  (281 s)
Wed Dec 30 07:02:17 UTC 2026
```

**Agent**

Passed. Next I'll check the outputs behind the new text and look at the figures.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json,base64,os,re
n=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'));k=0
for c in n['cells']:
    if c['cell_type']!='code': continue
    out=''
    for o in c['outputs']:
        if 'data' in o and 'image/png' in o['data']:
            open(os.environ['TMPDIR']+f'/f{k}.png','wb').write(base64.b64decode(o['data']['image/png']));k+=1
        out+=''.join(o.get('text',[]))
        if o['output_type']=='error' or o.get('name')=='stderr': print('ERR',str(o)[:300])
    for l in out.splitlines():
        if re.search(r'electrodes, [\d.]+ to|under five|variant|with none|P = |first cluster|time zero|F\(|share of|RMS|^  [a-z]+, ',l): print(l[:210])
print(k,'figures')
E
grep -n '\*\*' $TMPDIR/nb1.py | grep -v 'Result:' | cut -c1-120
grep -rnE "—|–|\brather\b" entries/gregory-2021 attempts/gregory-2021-01.yaml; git status --short entries attempts claims docs tools
```

```
Neighbours per channel: 0 to 8 ; symmetric: True ; channels with none in the authors' file, which no cluster can hold: ['PO5', 'PO6']
  social, valid against invalid: t(48) = 0.945, p = 0.3494, difference +0.0066
  social, valid against invalid: t(48) = 1.015, p = 0.3150, difference +0.0069
  social, valid against invalid: t(48) = 2.157, p = 0.0360, difference +0.0241
  social, valid against invalid: t(48) = 2.157, p = 0.0360, difference +0.0241
  social, valid against invalid: t(48) = 0.636, p = 0.5280, difference +0.0348
  social, valid against invalid: t(48) = -0.663, p = 0.5107, difference -0.0080
  social, valid against invalid: t(48) = 1.057, p = 0.2960, difference +0.0426
  social, valid against invalid: t(48) = 1.002, p = 0.3215, difference +0.0246
  social, valid against invalid: t(59) = 3.702, p = 0.0005, difference +0.0345
theta, pooled: social minus non-social, 47 participants, 61 electrodes, 2.5 to 3.5 s
     - P = 0.0206, 34 electrodes, 3.30 to 3.50 s (5 times); mean over the cluster social -0.78 dB, non-social -0.13 dB
     + P = 0.2597, 4 electrodes, 3.00 to 3.00 s (1 times); mean over the cluster social -0.19 dB, non-social -0.65 dB
     smallest P under five seeds: negative 0.0202 to 0.0222, positive 0.2486 to 0.2597
     variant, no minimum of neighbours: negative 0.0318, positive 0.1850
     variant, parametric threshold: negative 0.0182, positive 0.2336
     variant, PO5 and PO6 given neighbours: negative 0.0208, positive 0.2639
       electrodes of its first cluster: F8 FC1 FC2 FC6 C3 C4 T8 CP5 CP1 CP6 P7 P3 Pz P4 P8 POz O2 FC4 C5 C1 C2 C6 CP3 CP4 P5 P1 PO5 PO3 PO4 PO6 FT8 TP7 TP8 PO7 PO8 Oz
theta, mean: social minus non-social, 47 participants, 61 electrodes, 2.5 to 3.5 s
     - P = 0.0222, 32 electrodes, 3.30 to 3.50 s (5 times); mean over the cluster social -0.74 dB, non-social -0.16 dB
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python tools/entry.py check 2>&1 | tail -5; grep -n '\*\*' entries/gregory-2021/README.md; grep -n -i 'handover' -B2 -A12 docs/protocol.md | head -60
```

```
[--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: the following arguments are required: entry
645-- the claims file.
646-
647:`python tools/entry.py handover entries/<name>` builds these in
648:`executed/<name>/handover/` from the executed copy. The verifier also gets the
649-paper, under `paper/`, but checks the analysis against the claims file, and a
650-method detail the author took from the paper against the passage the author
651-cites. A place where the claims file misreads the paper is reported; the
652-revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
653-step 1.6, and does not change the claim. A reader answers it after the
654-attempt, in an `answer` run started by hand; the claim's outcome stays as
655-tested on the claims file, and a later attempt takes up any change.
656-
657-After the first round, fix what it found, re-run, and hand over the full
658-executed notebook for the second round. Record each round under
659-`verifications`, saying what was reviewed. Give the verifier's reasons in its
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python tools/entry.py check entries/gregory-2021; python tools/entry.py handover entries/gregory-2021; ls -la executed/gregory-2021 executed/gregory-2021/handover entries/gregory-2021; git check-ignore executed; date -u
```

```
0 error(s)
wrote executed/gregory-2021/handover
entries/gregory-2021:
total 220
drwxr-xr-x   3 runner runner  4096 Dec 30 06:57 .
drwxr-xr-x 731 runner runner 28672 Dec 30 06:26 ..
-rw-r--r--   1 runner runner  2842 Dec 30 06:55 README.md
drwxr-xr-x   2 runner runner  4096 Dec 30 06:57 __pycache__
-rw-r--r--   1 runner runner  1059 Dec 30 06:44 entry.yaml
-rw-r--r--   1 runner runner 63681 Dec 30 06:57 reproduce_gregory_2021.ipynb
-rw-r--r--   1 runner runner    45 Dec 30 06:44 requirements.in
-rw-r--r--   1 runner runner 73744 Dec 30 06:44 requirements.lock.txt
-rw-r--r--   1 runner runner 24851 Dec 30 06:55 vrwm.py

executed/gregory-2021:
total 404
drwxr-xr-x 4 runner runner   4096 Dec 30 07:02 .
drwxr-xr-x 3 runner runner   4096 Dec 30 06:44 ..
-rw-r--r-- 1 runner runner    318 Dec 30 07:02 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 06:57 .venv
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; rm -rf entries/gregory-2021/__pycache__; cat entries/gregory-2021/README.md; grep runtime entries/gregory-2021/entry.yaml; git status --short entries attempts claims docs tools
```

```
# Gregory, Wang & Kessler (2021) from OpenNeuro ds003702

Tests the findings of [Gregory et al. (2021)](https://doi.org/10.1093/scan/nsab123) on
[OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2. Participants in
virtual reality remembered kitchen items cued by an avatar's gaze or by a moving stick. The dataset holds the EEG of
47 participants, raw and as the authors cleaned it, the behaviour of 49, and the authors' scripts.

| Claim | Outcome |
|---|---|
| Location accuracy: cue type, validity, interaction, each cue (five claims) | Reproduced |
| Status accuracy: cue type, validity, interaction (three claims) | Reproduced |
| Reaction times, location and status (two claims) | Partially reproduced |
| Experiment 2 (two claims) and avatar ratings, on the authors' OSF tables | Reproduced |
| Theta rises and alpha falls at encoding | Partially reproduced |
| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced |
| Encoding theta: lower on valid trials with the social cue | Reproduced |
| Encoding theta: higher on valid trials with the non-social cue; topography (two claims) | Reproduced, on an assumption |
| Encoding theta: no interaction over all electrodes, an interaction over occipital ones (two claims) | Reproduced |
| Encoding alpha: lower on valid trials with each cue, no interaction (three claims) | Reproduced |
| Probe: no effect of validity | Reproduced |
[... 23 more lines not kept]
```

**Agent**

The attempt on Gregory et al. (2021) is finished: of 30 claims, 24 are reproduced, 4 partially reproduced, 2 not reproduced and none blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, committed or pushed.

## 1. Outcomes

P values for the EEG claims come from the cluster permutation tests; printed values are in brackets.

| Claim | Outcome | Main result |
|---|---|---|
| `fig2a-location-*` (5 claims) | Reproduced | The authors' collated table gives the printed ANOVA values. |
| `fig2b-status-*` (3) | Reproduced | Validity F = 5.96, p = 0.018. |
| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | Partial | No effects, but means are 0.15 to 0.21 s above the printed ones. Medians match within 0.003 s. |
| `fig2c-exp2-better-valid`, `supp-exp2-no-cue-type-or-interaction` | Reproduced | F = 33.33, 2.612 and 2.666, as printed. |
| `table1-avatars-humanlike` | Reproduced | All six means match. |
| `fig3-encoding-theta-up-alpha-down` | Partial | Alpha falls, but anterior theta averages -0.03 and -0.06 dB. |
| `fig4a-cue-shift-theta-lower-social` | Reproduced | P = 0.021 (0.023) |
| `cue-shift-alpha-no-difference` | Reproduced | Smallest P = 0.083, or 0.073 with the other averaging |
| `eye-contact-no-difference` | Reproduced | Smallest P = 0.111, or 0.081 with the other averaging |
| `fig4b-encoding-theta-social-lower-valid` | Reproduced | P = 0.012 (0.012) |
| `fig4b-encoding-theta-nonsocial-higher-valid` | Reproduced, assumed | P = 0.043 (0.044) |
| `encoding-theta-topography` | Reproduced, assumed | The non-social cluster is posterior only; the social one is wider. |
| `encoding-theta-interaction-all-electrodes` | Reproduced | P = 0.119 (> 0.10) |
| `encoding-theta-interaction-occipital` | Reproduced | P = 0.030, 0.023 and 0.006 under three readings (0.046) |
| `fig4c-encoding-alpha-social-lower-valid`, `fig4c-encoding-alpha-nonsocial-lower-valid` | Reproduced | P = 0.0004 for each |
| `encoding-alpha-no-interaction` | Reproduced | Smallest P = 0.141 (> 0.20) |
| `probe-no-validity-effect` | Reproduced | Smallest P = 0.114 |
| `supp-edan-absent` | Partial | No laterality effect, but a large cue type effect (F = 62.6 and 65.2) |
| `supp-adan-cue-type`, `supp-adan-laterality-reversed` | Not reproduced | Both effects are significant in the opposite direction. |
| `supp-adan-no-interaction` | Reproduced | p = 0.458 and 0.492 |

The two ADAN failures may come from the timing definition, not the data. With time zero at 2.5 s instead of the cue shift at 3 s, both effects have the printed direction. The match is not exact, because the ADAN interaction then becomes significant.

## 2. Dataset, assumption and questions

**Problems in the dataset**
- **Filter leak (major):** in the cleaned epochs, valid and invalid trials differ before the items appear. In the eight raw recordings I checked, the authors' two-pass filter creates this difference.
- **Trial codes:** the first stick trial has the wrong condition code in 7 participants, and the wrong validity in 3 of them.
- **Missing data:** `sub-02`, `sub-07` and `sub-36` lack the end of one block. `sub-08` and `sub-47` have no EEG.
- **File format:** all 47 raw headers name data files that are not in the dataset, and there are no events files.
- **Neighbours file:** PO5 and PO6 have no neighbours, so no cluster can include them, yet Figure 4 lists both. Adding links changes no outcome, but P for the authors' 19-electrode variant goes from 0.047 to 0.056.
- **Rounding:** most accuracies in the collated table are rounded to two decimals, without a note.

**Problems in the paper**
- Removing trials with artefacts affected only 3 participants.
- The script and the text disagree on alpha and on the occipital electrodes.
- Two printed statistics do not fit their P values: t = 1.102 with P = 0.315, and F = 0.142 with P = 0.798.

**Assumption:** the P of one tail is held against 0.05. The paper calls P = 0.044 significant, which needs this. Two outcomes rest on it.

**Questions for the paper's authors**
1. What event was time zero in the ERP analysis?
2. Are the printed cluster P values those of one tail, held against 0.05?
3. Were reaction times summarised by medians?

I asked no questions of a reader.

## 3. Protocol points

1. The task says to start from `*_events.tsv`, but the dataset has none. I used the `.vmrk` markers, `trialinfo` and the behaviour tables.
2. The reaction time criterion decides on means, though the data point to medians. I applied it as written, which gives "partial".
3. The Methods use alpha 0.05 and the script 0.025. I followed the Methods and marked the outcome as assumed where it matters.
4. The claims file, following the supplement, says the ERP data are on OSF. They are not in the project's file list, so I used the cleaned epochs and recorded a finding.
5. The protocol does not say how to pin OSF inputs. I recorded file id, version and SHA-256.
6. There is no category for a failure that an undocumented setting may explain. I kept "not reproduced" and gave the 2.5 s variant in the notes.
7. The Figure 3 criterion uses the mean over 3.5 to 4 s, which hides a short theta rise near 3.75 s. I applied it and described the rise.
8. There is no seed rule for claims with several tests. I added 0 to 3 to the claim's seed, one per test.
9. There is no rule for an authors' file that conflicts with the paper's figure, as with PO5 and PO6. I kept the file for the main result and showed added links as a variant.

## 4. Runtime and failures

- **Runtime:** the final notebook run took 281 s. Work ran from 06:06 to about 07:03 UTC.
- **Failures:** all three full runs passed. A few commands failed on relative paths or missing arguments and were rerun, with no effect on results.
- **After the first run:** I corrected several numbers in the notebook's conclusions to match its output, then reran it.

The attempt record is `attempts/gregory-2021-01.yaml`, the entry is in `entries/gregory-2021/`, and the handover is in `executed/gregory-2021/handover/` (git-ignored).

## End of run

79 turns, 41 minutes, $6.39 at API prices, result: success.
