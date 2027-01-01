# gurunandan-2020 · author · run 52966593543

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives; nproc; free -g; wc docs/*.md README.md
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

**Agent calls Read**

```json
{
 "file_path": "claims/gurunandan-2020.yaml"
}
```

```
1	# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
2	# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
3	# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
4	# OPENNEURO:ds003545 (Experiment II).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
7	#
8	# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
9	# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
10	# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
11	# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
12	# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
13	# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
14	#
15	# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
16	#
17	# Datasets. The titles and archive descriptions only were read. ds003542 "Adult language learners" (34
18	# learners, "intermediate or advanced") is Experiment I, and ds003545 "Adolescent language learners" (24
19	# learners, two time points 3 months apart) is Experiment II. Each description says that its derivatives
20	# folder contains the laterality index data for that experiment's results. The paper gives no version of
[... 822 more lines not kept]
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results/ba0oftcee.txt

Preview (first 2KB):
Thu Dec 31 12:57:22 UTC 2026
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
cat README.md | head -250; cat docs/archives/openneuro.md; ls entries/fouke-2025 paper papers/author-notes 2>/dev/null; ls questions | head -5; cat papers/datasets/gurunandan-2020.yaml; ls papers/author-notes entries attempts claims 2>/dev/null| grep -i gurun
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
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '1,400p' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; ls -la; python3 - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb'))[:1]:
    nb=json.load(open(f)); print(nb['metadata'])
    for c in nb['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
cd ../..; cat attempts/fouke-2025-01.yaml | cut -c1-900 | head -330; cat docs/design.md | head -150
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results/bsue841s8.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; python3 - <<E
t=open("$P/badn6yjt9.txt").read()
i=t.find('Materials and Methods'); print(len(t),i)
j=t.find('Discussion',i+100)
print(t[i:i+24000])
E
```

```
50181 7969
Materials and Methods

## Participants

## Experiment I: basic versus advanced level language learners (cross-sectional)

The final experiment sample consisted of 29 right-handed native Spanish adults (mean age = 43.7 ± 9.7 years; 15 female) studying Basque in the same language school at either the basic (A2 level, n = 14) or advanced level (C1 level, n = 15). The proficiency levels correspond to those specified by the Common European Framework of Reference for Languages (CEFR). Participants were from the Basque Country, Spain; they grew up primarily exposed to Spanish at home and in school, with little early Basque exposure, and had limited knowledge of English or other languages (no difference between groups, p = 0.83). The two groups of learners were matched on age, gender, IQ, and Spanish proficiency ( Table 1 ). Data from five other participants were discarded because of excessive head motion during MRI scanning, and these were not counted in the final sample.

Participant demographics and linguistic scores

Participant demographics and linguistic scores

Experiment I

Experiment II

Basic proficiency group

Advanced proficiency group
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; head -c 26000 $P/bsue841s8.txt | tail -c 24000
```

```
n than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
| Figures 2 to 4: imaging and head-fixed tail tracking (nine claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files carry no names for their stimulus codes. The names come from the paper's analysis
notebook and the protocol file of its stimulus software, so most claims use these outside inputs.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fouke-2025-01.yaml`](../../attempts/fouke-2025-01.yaml).

- `reproduce_fouke_2025.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  files.
- `omr.py`: loading the files, the stimulus names, and the trial measures of the paper's code, with
  the angular acceleration of the Methods. Other notebooks on this dandiset can import it.
total 156
drwxr-xr-x   2 runner runner  4096 Dec 31 12:42 .
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,collections,os
for d in ['ds003542','ds003545']:
    q='{ snapshot(datasetId: "%s", tag: "1.0.0") { created description { Name BIDSVersion Authors ReferencesAndLinks HowToAcknowledge DatasetDOI } readme files(recursive: true) { filename size annexed directory id urls } } dataset(id:"%s"){ snapshots { tag created } } }'%(d,d)
    r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})
    j=json.load(urllib.request.urlopen(r)); s=j['data']['snapshot']
    print(d,j.get('errors'),j['data']['dataset'],s['created'],s['description']); print(s['readme'])
    F=[f for f in s['files'] if not f['directory']]
    json.dump(F,open(os.environ['TMPDIR']+'/'+d+'.json','w'))
    print(len(F),sum(f['size'] for f in F)/1e9)
    for f in F:
        n=f['filename']
        if '/' not in n or n.startswith('deriv') or n.startswith('sub-01/') or n.startswith('code'): print(n,f['size'],f['id'],f['urls'][0][:110])
    print(collections.Counter(f['filename'].split('/',1)[1].replace(f['filename'].split('/')[0],'S') if '/' in f['filename'] else 'top' for f in F).most_common(60))
E
python3 $TMPDIR/ls.py
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results/ba2wwniw6.txt

Preview (first 2KB):
ds003542 None {'snapshots': [{'tag': '1.0.0', 'created': '2021-02-23T20:55:46.000Z'}]} 2021-02-23T20:55:46.000Z {'Name': 'Adult language learners', 'BIDSVersion': '1.5.0-dev', 'Authors': ['Kshipra Gurunandan', 'Manuel Carreiras', 'Pedro M. Paz-Alonso'], 'ReferencesAndLinks': ['https://doi.org/10.1016/j.neuroimage.2019.116040', 'https://doi.org/10.1523/JNEUROSCI.0851-20.2020', 'Gurunandan, K., Carreiras, M., & Paz-Alonso, P.M. (2019). Functional plasticity associated with language learning in adults. NeuroImage, 201. Doi:10.1016/j.neuroimage.2019.116040', 'Gurunandan, K., Arnaez-Telleria, J., Carreiras, M., & Paz-Alonso, P.M. (2020). Converging evidence for differential specialization and plasticity of language systems. Journal of Neuroscience, 40(50), 9715-9724. Doi:10.1523/JNEUROSCI.0851-20.2020'], 'HowToAcknowledge': 'Please cite one of these papers:https://doi.org/10.1016/j.neuroimage.2019.116040 or https://doi.org/10.1523/JNEUROSCI.0851-20.2020', 'DatasetDOI': '10.18112/openneuro.ds003542.v1.0.0'}
Study design:

34 adult language learners aged 20-70 were recruited from a language school. Subjects were at either intermediate or advanced levels of learning the same second language. Subjects performed semantic comprehension (reading and speech) and verbal production tasks in the MRI scanner in their native and new languages.

----------------------------------

Publications using this dataset:

[1] Gurunandan, K., Carreiras, M., & Paz-Alonso, P.M. (2019). Functional plasticity associated with language learning in adults. NeuroImage, 201. Doi:10.1016/j.neuroimage.2019.116040
- Data: comprehension task from this dataset.
- Summary: In this work, we examined different dimensions of learning-dependent plasticity of reading and speech compr
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; cut -c1-230 $P/ba2wwniw6.txt | tail -n +8 | head -c 28000; tail -c 5000 $P/ba2wwniw6.txt
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results/bn4p2to49.txt

Preview (first 2KB):
Publications using this dataset:

[1] Gurunandan, K., Carreiras, M., & Paz-Alonso, P.M. (2019). Functional plasticity associated with language learning in adults. NeuroImage, 201. Doi:10.1016/j.neuroimage.2019.116040
- Data: comprehension task from this dataset.
- Summary: In this work, we examined different dimensions of learning-dependent plasticity of reading and speech comprehension in intermediate and advanced adult language learners, i.e. after the initial effort of adult second lan

[2] Gurunandan, K., Arnaez-Telleria, J., Carreiras, M., & Paz-Alonso, P.M. (2020). Converging evidence for differential specialization and plasticity of language systems. Journal of Neuroscience, 40(50), 9715-9724. Doi:10.1523/JNE
- Data: comprehension and production tasks from this dataset + comprehension and production tasks from a longitudinal dataset (available at [add link]).
- Summary: In this work, we put together cross-sectional and longitudinal studies in a comprehensive examination of the flexibility of lateralisation, i.e. is hemispheric lateralisation of language processing fixed in early childh

----------------------------------

The derivatives folder contains the laterality index data for Experiment-1 results presented in Gurunandan et al. (2020).

----------------------------------

[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; python3 - <<E
t=open("$P/badn6yjt9.txt").read()
i=t.find('MANOVAs revealed significant differences')
print(t[i:i+2200])
import re
for k in ['Experiment II','within a relatively','openneuro','OpenNeuro','github','osf','bilateral']:
    for m in re.finditer(k,t[i+2200:]): 
        a=i+2200+m.start(); print('>>',k,t[max(0,a-250):a+250].replace('\n',' '))
E
```

```
MANOVAs revealed significant differences between comprehension and production (Experiment I: basic proficiency group: F (1.8,65.2) = 11.73, p = 0.0005; advanced proficiency group: F (1.9,63.8) = 22.96, p = 0.00000002; Experiment II: before training: F (1.7,73.2) = 21.67, p = 0.0000002, after training: F (1.7,70.7) = 38.94, p = 0.0000000000004), and with increasing proficiency, comprehension, and production dissociated further (Experiment I: the advanced proficiency group displayed 1042.35% greater comprehension–production dissociation than the basic proficiency group, Mann–Whitney U test of group difference in cluster separation: W = 67 398, p = 0.000000000003; Experiment II: participants displayed 47.38% increase in comprehension–production dissociation after training, Wilcoxon signed-rank test of post-training change in cluster separation: V = 101769, p = 0.0000000000000002). There were no significant differences in L1–Ln joint distribution between reading and speech comprehension (Experiment I: basic proficiency group: F (1.9,45.5) = 1.84, p = 0.18; advanced proficiency group: F (1.7,41.4) = 0.32, p = 0.71; Experiment II: before training: F (1.9,71.2) = 1.98, p = 0.15; after training: F (1.8,60.5) = 2.09, p = 0.13), and reading and speech comprehension converged further with increasing proficiency (Experiment I: the advanced group displayed 87.27% greater comprehension–production overlap than the basic group, Mann–Whitney U test of group difference in cluster separation: W = 18073, p = 0.177; Experiment II: participants displayed 27.13% increase in comprehension–production overlap after training, Wilcoxon signed-rank test of post-training change in cluster separation: V = 39 306, p = 0.0005).

IA–IIB , Modality-wise clustering (comprehension vs production, I ; reading vs speech comprehension, II ) in joint distributions of L1–Ln lateralization indices plotted as a function of Group in Experiment I ( A ) and as a function of Training in Experiment II ( B ). A join
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,urllib.request
T=os.environ['TMPDIR']
for d in ['ds003542','ds003545']:
    F=json.load(open(f'{T}/{d}.json')); print('=====',d,len(F))
    for f in F:
        n=f['filename']
        if '/' not in n or n.startswith('deriv'): print(n,f['size'],f['id'][:44])
    subs=sorted({f['filename'].split('/')[0] for f in F if f['filename'].startswith('sub-')}); print(len(subs),subs)
    for f in F:
        if f['filename'].startswith(subs[0]+'/'): print(f['filename'],f['size'])
    for f in F:
        n=f['filename']
        if ('/' not in n or n.startswith('deriv')) and f['size']<40000:
            t=urllib.request.urlopen(f['urls'][0].replace(' ','%20')).read()
            print('#####',n); print(t.decode('utf8','replace')[:3500])
E
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results/bm3v001ck.txt

Preview (first 2KB):
===== ds003542 1344
README 1954 94fde19ed3ac4c34eb271e8ee28541094a3383ae
dataset_description.json 1046 78c1104f2c8415049e9e931469f94d980680dcf2
.bidsignore 12 a42bea3cc96ab826e9adbe63b2c4ec3961473cf9
.gitattributes 284 cbe8be6ae0096250c16bdc3640e50742989569e1
participants.json 969 ed985465ad368df9cff37928fa550b36911632a0
participants.tsv 1001 0c6c69b41d9ad02e1a3e6e7be3b466fc9615263b
derivatives/README 1069 df89e57cba2e2a1db6ccdfbbe9416c398ff65b44
derivatives/JNeuro_LI_data_experiment1.xlsx 23745 MD5E-s23745--ff64c1835c94f942ccb149e03ee4a2a
derivatives/mask/language.hdr 352 MD5E-s352--4f8f8a3f02b3a69e9655c893cc3f8487.
derivatives/mask/language.img 3610516 MD5E-s3610516--872990630b875c514888c81147fab
34 ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23', 'sub-24', 'sub-25', 'sub-26', 'sub-27', 'sub-28', 'sub-29', 'sub-30', 'sub-31', 'sub-32', 'sub-33', 'sub-34']
sub-01/func/sub-01_task-compL1_run-1_bold.json 1269
sub-01/func/sub-01_task-compL1_run-1_bold.nii.gz 28353338
sub-01/func/sub-01_task-compL1_run-1_events.json 890
sub-01/func/sub-01_task-compL1_run-1_events.tsv 831
[... 15 more lines not kept]
```

**Agent**

The authors deposited their laterality indices for both experiments, plus the ROI mask. That makes most claims directly testable. Reading the rest of the metadata now.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; sed -n '22,60p' $P/bm3v001ck.txt; head -c 30000 $P/bm3v001ck.txt| sed -n '60,1000p' | grep -v 'JFIF' | head -c 24000
```

```
sub-01/func/sub-01_task-compL1_run-3_bold.nii.gz 28252421
sub-01/func/sub-01_task-compL1_run-3_events.json 890
sub-01/func/sub-01_task-compL1_run-3_events.tsv 837
sub-01/func/sub-01_task-compLn_run-1_bold.json 1272
sub-01/func/sub-01_task-compLn_run-1_bold.nii.gz 28589253
sub-01/func/sub-01_task-compLn_run-1_events.json 890
sub-01/func/sub-01_task-compLn_run-1_events.tsv 835
sub-01/func/sub-01_task-compLn_run-2_bold.json 1275
sub-01/func/sub-01_task-compLn_run-2_bold.nii.gz 28655362
sub-01/func/sub-01_task-compLn_run-2_events.json 890
sub-01/func/sub-01_task-compLn_run-2_events.tsv 833
sub-01/func/sub-01_task-compLn_run-3_bold.json 1272
sub-01/func/sub-01_task-compLn_run-3_bold.nii.gz 28415666
sub-01/func/sub-01_task-compLn_run-3_events.json 890
sub-01/func/sub-01_task-compLn_run-3_events.tsv 832
sub-01/func/sub-01_task-prodL1_run-1_bold.json 1371
sub-01/func/sub-01_task-prodL1_run-1_bold.nii.gz 55085409
sub-01/func/sub-01_task-prodL1_run-1_events.json 661
sub-01/func/sub-01_task-prodL1_run-1_events.tsv 555
sub-01/func/sub-01_task-prodL1_run-2_bold.json 1377
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "openpyxl|pandas|scipy|nibabel|statsmodels"; which uv; python3 --version
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94c7481a-df91-47b0-81c3-4168562c3bad/tool-results; sed -n '80,1000p' $P/bm3v001ck.txt | tr -cd '\11\12\15\40-\176' | cut -c1-300 | grep -v '^\s*$' | head -c 24000
```

```
- Pedro M. Paz-Alonso [removed: an e-mail address]
##### dataset_description.json
{
    "Name": "Adult language learners",
    "BIDSVersion": "1.5.0-dev",
    "DatasetType": "raw",
    "Authors": [
        "Kshipra Gurunandan",
        "Manuel Carreiras",
        "Pedro M. Paz-Alonso"
    ],
    "HowToAcknowledge": "Please cite one of these papers:https://doi.org/10.1016/j.neuroimage.2019.116040 or https://doi.org/10.1523/JNEUROSCI.0851-20.2020",
    "ReferencesAndLinks": [
        "https://doi.org/10.1016/j.neuroimage.2019.116040",
        "https://doi.org/10.1523/JNEUROSCI.0851-20.2020",
        "Gurunandan, K., Carreiras, M., & Paz-Alonso, P.M. (2019). Functional plasticity associated with language learning in adults. NeuroImage, 201. Doi:10.1016/j.neuroimage.2019.116040",
        "Gurunandan, K., Arnaez-Telleria, J., Carreiras, M., & Paz-Alonso, P.M. (2020). Converging evidence for differential specialization and plasticity of language systems. Journal of Neuroscience, 40(50), 9715-9724. Doi:10.1523/JNEUROSCI.0851-20.2020"
    ],
    "DatasetDOI": "10.18112/openneuro.ds003542.v1.0.0",
    "License": "CC0"
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q pandas openpyxl scipy statsmodels nibabel fsspec aiohttp requests nbformat pyyaml jsonschema matplotlib && python - <<'E'
import json,os,urllib.request,io,openpyxl
T=os.environ['TMPDIR']
for d in ['ds003542','ds003545']:
    for f in json.load(open(f'{T}/{d}.json')):
        if f['filename'].endswith('.xlsx'):
            print('=====',f['filename'],f['urls'][0])
            wb=openpyxl.load_workbook(io.BytesIO(urllib.request.urlopen(f['urls'][0]).read()),data_only=True)
            for ws in wb:
                print('---',ws.title,ws.dimensions)
                for i,r in enumerate(ws.iter_rows(values_only=True)):
                    if i<12: print(r)
E
```

```
===== derivatives/JNeuro_LI_data_experiment1.xlsx https://s3.amazonaws.com/openneuro.org/ds003542/derivatives/JNeuro_LI_data_experiment1.xlsx?versionId=4PcslA3HwR67mIvSU1Pj8RvBI0BPCtKh
--- Reading_comprehension_L1 A1:D33
('#', 'participant_id', 'Group', 'Reading Comprehension L1')
(None, None, None, None)
(1, 'sub-17', 'Basic', 0.52)
(2, 'sub-18', 'Basic', 0.19)
(3, 'sub-19', 'Basic', 0.52)
(4, 'sub-20', 'Basic', 0.2)
(5, 'sub-21', 'Basic', -0.3)
(6, 'sub-22', 'Basic', -0.39)
(7, 'sub-23', 'Basic', -0.02)
(8, 'sub-24', 'Basic', 0.45)
(9, 'sub-25', 'Basic', 0.17)
(10, 'sub-26', 'Basic', 0.4)
--- Speech_comprehension_L1 A1:D31
('#', 'participant_id', 'Group', 'Speech Comprehension L1')
(None, None, None, None)
(1, 'sub-17', 'Basic', 0.087)
(2, 'sub-18', 'Basic', -0.47)
(3, 'sub-19', 'Basic', -0.21)
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; cat > li.py <<'E'
import json,os,urllib.request,io,openpyxl,pandas as pd
T=os.environ['TMPDIR']
def load(d):
    f=[f for f in json.load(open(f'{T}/{d}.json')) if f['filename'].endswith('.xlsx')][0]
    wb=openpyxl.load_workbook(io.BytesIO(urllib.request.urlopen(f['urls'][0]).read()),data_only=True)
    R=[]
    for ws in wb:
        sub=None
        for row in ws.iter_rows(min_row=2):
            v=[c.value for c in row]
            if any(x is not None for x in v):
                R.append((ws.title,row[0].row,v[0],v[1],v[2],v[3],row[3].fill.fill_type,row[3].fill.fgColor.rgb if row[3].fill.fill_type else None, type(v[3]).__name__))
    return pd.DataFrame(R,columns='sheet row n sub grp li fill color type'.split())
if __name__=='__main__':
    pd.set_option('display.width',250,'display.max_rows',900,'display.max_columns',40)
    for d in ['ds003542','ds003545']:
        x=load(d); print(d,x.type.value_counts().to_dict(),x.color.value_counts(dropna=False).to_dict(), x.grp.value_counts(dropna=False).to_dict())
        x['s']=x.li.map(lambda v: f'{v}')+x.fill.map(lambda f:'*' if f else '')
        print(x.pivot_table(index=['grp','sub'] if d=='ds003542' else ['sub','grp'],columns='sheet',values='s',aggfunc='|'.join,dropna=False).dropna(how='all'))
        print(x[x['sub'].isna()|~x['sub'].astype(str).str.startswith('sub')])
        print(x.groupby(['sheet','grp']).li.agg(['count','mean','std','min','max']))
E
python li.py
```

```
Exit code 1
ds003542 {'float': 176, 'str': 5} {None: 168, 'FFFFEB9C': 9, Values must be of type <class 'str'>: 4} {'Basic': 90, 'Advanced': 90, nan: 1}
sheet            Reading_comprehension_L1 Reading_comprehension_Ln Speech_comprehension_L1 Speech_comprehension_Ln Verbal_production_L1 Verbal_production_Ln
grp      sub                                                                                                                                                
Advanced sub-01                     0.62*                   -0.64*                   0.26*                   0.59*                0.73*                0.35*
         sub-02                   -0.072*                   -0.15*                  -0.19*                    0.2*               -0.34*               -0.41*
         sub-03                     0.62*                    0.22*                  -0.19*                   0.34*                0.77*                0.84*
         sub-04                     0.61*                   -0.19*                -0.0029*                   0.37*               -0.46*               -0.53*
         sub-05                     0.39*                   -0.18*                  -0.13*                 -0.013*                0.58*                0.68*
         sub-06                     0.58*                   -0.63*                  -0.18*                  0.077*                 0.6*                0.42*
         sub-07                      NA**                      NA*                     NA*                     NA*                0.61*                0.02*
         sub-09                      0.4*                    0.34*                    0.3*                   0.11*                0.86*                0.51*
         sub-10                    -0.69*                    0.19*                   0.59*                   0.15*                0.17*                0.54*
         sub-11                    -0.19*                   0.044*                  0.076*                  -0.34*       
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; python - <<'E'
import json,os,urllib.request
T=os.environ['TMPDIR']
for d,s in [('ds003542','sub-01'),('ds003545','sub-01')]:
    F={f['filename']:f for f in json.load(open(f'{T}/{d}.json'))}
    k=[n for n in F if n.startswith(s) and ('run-1' in n) and (n.endswith('events.tsv') or n.endswith('.json')) ]
    for n in k[:16] if d=='ds003542' else k[:4]:
        t=urllib.request.urlopen(F[n]['urls'][0]).read().decode()
        print('##',n); print(t[:1500 if 'json' in n else 900])
E
```

```
## sub-01/func/sub-01_task-compL1_run-1_bold.json
{
	"TaskName": "compL1",
	"Manufacturer": "Siemens",
	"ManufacturersModelName": "TrioTim",
	"AcquisitionNumber": 1,
	"InstitutionName": "BCBL",
	"InstitutionAddress": "Mikeletegi_69_San_Sebastian_District_ES_20009",
	"DeviceSerialNumber": "35414",
	"SoftwareVersions": "syngo_MR_B17",
	"ProcedureStepDescription": "CRANEO_FUNCIONAL",
	"ScanningSequence": "EP",
	"SequenceVariant": "SK",
	"SeriesDescription": "ep2d_PiN_L1_Run1",
	"ProtocolName": "ep2d_PiN_L1_Run1",
	"SequenceName": "_epfid2d1_64",
	"ImageType": ["ORIGINAL", "PRIMARY", "FMRI", "NONE", "ND", "MOSAIC"],
	"AcquisitionTime": "15:17:6.482500",
	"MagneticFieldStrength": 3,
	"FlipAngle": 80,
[... 750 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; sed -i 's/^    pd.set_option.*/    pd.set_option("display.width",250,"display.max_rows",900,"display.max_columns",40)/; s/if f else/if isinstance(f,str) else/; s/x.groupby(\[.sheet.,.grp.\]).li.agg/x.assign(li=pd.to_numeric(x.li,errors="coerce")).groupby(["sheet","grp"]).li.agg/' li.py; sed -i "s/row\[3\].fill.fgColor.rgb if row\[3\].fill.fill_type else None/(str(row[3].fill.fgColor.rgb)[:8]+'|'+str(row[3].fill.fgColor.theme)[:8]) if row[3].fill.fill_type else None/" li.py; python li.py; python - <<'E'
import li,pandas as pd
for d in ['ds003542','ds003545']:
    x=li.load(d); print(x[x.color.notna()].to_string())
E
```

```
ds003542 {'float': 176, 'str': 5} {nan: 168, 'FFFFEB9C|Values m': 9, 'Values m|0': 4} {'Basic': 90, 'Advanced': 90, nan: 1}
sheet           Reading_comprehension_L1 Reading_comprehension_Ln Speech_comprehension_L1 Speech_comprehension_Ln Verbal_production_L1 Verbal_production_Ln
grp      sub                                                                                                                                               
Advanced sub-01                     0.62                    -0.64                    0.26                    0.59                 0.73                 0.35
         sub-02                   -0.072                    -0.15                   -0.19                     0.2               -0.34*                -0.41
         sub-03                     0.62                     0.22                   -0.19                    0.34                 0.77                 0.84
         sub-04                     0.61                    -0.19                 -0.0029                    0.37               -0.46*               -0.53*
         sub-05                     0.39                    -0.18                   -0.13                  -0.013                 0.58                 0.68
         sub-06                     0.58                    -0.63                   -0.18                   0.077                  0.6                 0.42
         sub-07                     NA**                      NA*                     NA*                     NA*                 0.61                 0.02
         sub-09                      0.4                     0.34                     0.3                    0.11                 0.86                 0.51
         sub-10                    -0.69                     0.19                   0.59*                   0.15*                 0.17                 0.54
         sub-11                    -0.19                    0.044                   0.076                   -0.34                 0.43                 0.72
    
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; cat > ex.py <<'E'
import li,pandas as pd,numpy as np
from scipy import stats
def wide(d,excl):
    x=li.load(d); x=x[x['sub'].notna()].copy(); x['v']=pd.to_numeric(x.li,errors='coerce')
    if excl: x.loc[x.color.fillna('').str.startswith('FFFFEB9C'),'v']=np.nan
    x['mod']=x.sheet.str.split('_').str[0]; x['lang']=x.sheet.str[-2:]
    return x.pivot_table(index=['sub','grp','mod'],columns='lang',values='v',dropna=False).dropna(how='all').reset_index(), x
for d,g in [('ds003542',['Basic','Advanced']),('ds003545',['Before','After'])]:
  for excl in [True,False]:
    w,x=wide(d,excl); print('=====',d,'excl',excl)
    M=['Reading','Speech','Verbal']
    for a,b in [(0,2),(1,2),(0,1)]:
        A=x[x['mod']==M[a]];B=x[x['mod']==M[b]]
        u=stats.mannwhitneyu(A.v.dropna(),B.v.dropna())
        m=A.merge(B,on=['sub','grp','lang']).dropna(subset=['v_x','v_y'])
        s=stats.wilcoxon(m.v_x,m.v_y); dd=m.v_x-m.v_y; r=stats.rankdata(abs(dd[dd!=0])); V=r[dd[dd!=0]>0].sum()
        print(M[a],M[b],'U',u.statistic,u.pvalue,'n',A.v.count(),B.v.count(),'| V',V,s.pvalue,len(m))
    w['ldi']=(w.L1-w.Ln).abs()*np.where(w.L1*w.Ln<0,1,-1)
    w['absd']=(w.L1-w.Ln).abs()
    c=w.dropna(subset=['L1','Ln'])
    for mm in ['all']+M:
        q=c if mm=='all' else c[c['mod']==mm]
        for v in ['ldi','absd']:
            if d=='ds003542':
                a=q[q.grp==g[0]][v];b=q[q.grp==g[1]][v]; u=stats.mannwhitneyu(a,b); 
                sp=np.sqrt(((len(a)-1)*a.var()+(len(b)-1)*b.var())/(len(a)+len(b)-2))
                print(mm,v,'U',u.statistic,round(u.pvalue,4),len(a),len(b),'dmed',round((b.median()-a.median())/sp,2),'dmean',round((b.mean()-a.mean())/sp,2))
            else:
                p=q.pivot(index=['sub','mod'],columns='grp',values=v).dropna(); dd=p.Before-p.After;r=stats.rankdata(abs(dd)); 
                print(mm,v,'V',r[dd>0].sum(),round(stats.wilcoxon(dd).pvalue,4),len(p),'d',round(-dd.mean()/dd.std(),2),round(-dd.mean()/np.sqrt((p.Before.var()+p.After.var())/2),2),round(-dd.mean()/p.Before.std(),2))
    for mm in M:
        rr=[]
        for gg in g:
            q=c[(c['mod']==mm)&(c.grp==gg)]; r=stats.pearsonr(q.L1,q.Ln); rr.append(r[0]); print(mm,gg,len(q),'r',round(r[0],3),'p',round(r[1],3))
        print('   q',round(np.arctanh(rr[0])-np.arctanh(rr[1]),3))
E
python ex.py
```

```
===== ds003542 excl True
Reading Verbal U 787.0 1.3108387208094857e-06 n 56 59 | V 170.5 2.3352549016827315e-06 52
Speech Verbal U 413.5 3.61048936682034e-11 n 52 59 | V 65.0 8.127324048073823e-08 48
Reading Speech U 1744.5 0.0765297672912352 n 56 52 | V 872.0 0.09559734442994436 52
all ldi U 811.0 0.7915 42 40 dmed 0.0 dmean 0.22
all absd U 613.5 0.036 42 40 dmed 0.44 dmean 0.46
Reading ldi U 60.0 0.0849 14 14 dmed 1.39 dmean 0.76
Reading absd U 47.0 0.0203 14 14 dmed 1.25 dmean 1.12
Speech ldi U 61.0 0.2382 13 13 dmed 1.14 dmean 0.38
Speech absd U 88.0 0.8777 13 13 dmed 0.09 dmean -0.22
Verbal ldi U 167.5 0.0014 15 13 dmed -0.57 dmean -1.0
Verbal absd U 53.5 0.045 15 13 dmed 0.56 dmean 0.24
Reading Basic 14 r 0.426 p 0.129
Reading Advanced 14 r -0.594 p 0.025
   q 1.139
Speech Basic 13 r 0.054 p 0.861
Speech Advanced 13 r -0.222 p 0.466
   q 0.28
Verbal Basic 15 r 0.242 p 0.385
Verbal Advanced 13 r 0.214 p 0.484
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; cat > ex2.py <<'E'
import li,pandas as pd,numpy as np, itertools
from scipy import stats
def L(d):
    x=li.load(d); x=x[x['sub'].notna()].copy(); x['v']=pd.to_numeric(x.li,errors='coerce')
    x['y']=x.color.fillna('').str.startswith('FFFFEB9C'); x['mod']=x.sheet.str.split('_').str[0]; x['lang']=x.sheet.str[-2:]; return x
for d in ['ds003542','ds003545']:
    x=L(d); g=x.groupby(['sheet','grp']).v
    x['z']=(x.v-g.transform('mean'))/g.transform('std'); x['z0']=(x.v-g.transform('mean'))/g.transform(lambda s:s.std(ddof=0))
    h=x.groupby(['sheet']).v; x['zp']=(x.v-h.transform('mean'))/h.transform('std')
    print(x[x.y|(x.z.abs()>1.95)|(x.zp.abs()>1.95)][['sheet','sub','grp','v','y','z','z0','zp']].round(2).to_string())
x=L('ds003542'); x.loc[x.y,'v']=np.nan
w=x.pivot(index=['sub','grp','mod'],columns='lang',values='v').dropna().reset_index(); w['a']=(w.L1-w.Ln).abs()
def u(q): return stats.mannwhitneyu(q[q.grp=='Basic'].a,q[q.grp=='Advanced'].a)
R=w[w['mod']=='Reading']
for n in [1,2]:
  for c in itertools.combinations(R['sub'],n):
    r=u(R[~R['sub'].isin(c)]).statistic; al=u(w[~((w['mod']=='Reading')&w['sub'].isin(c))])
    if abs(r-41)<.1 : print(c,r,al.statistic,al.pvalue)
E
python ex2.py
```

```
sheet     sub       grp     v      y     z    z0    zp
22   Reading_comprehension_L1  sub-10  Advanced -0.69  False -1.66 -1.72 -2.03
35    Speech_comprehension_L1  sub-22     Basic -0.71   True -2.19 -2.28 -2.60
52    Speech_comprehension_L1  sub-10  Advanced  0.59   True  2.09  2.17  2.09
67   Reading_comprehension_Ln  sub-25     Basic -0.30  False -2.25 -2.34 -1.38
73   Reading_comprehension_Ln  sub-01  Advanced -0.64  False -1.81 -1.88 -2.36
78   Reading_comprehension_Ln  sub-06  Advanced -0.63  False -1.79 -1.86 -2.33
93    Speech_comprehension_Ln  sub-22     Basic -0.54   True -1.76 -1.83 -2.15
110   Speech_comprehension_Ln  sub-10  Advanced  0.15   True  0.08  0.08  0.05
111   Speech_comprehension_Ln  sub-11  Advanced -0.34  False -1.97 -2.04 -1.51
128      Verbal_production_L1  sub-28     Basic -0.20   True -2.16 -2.22 -1.91
135      Verbal_production_L1  sub-02  Advanced -0.34   True -2.02 -2.09 -2.32
137      Verbal_production_L1  sub-04  Advanced -0.46   True -2.33 -2.41 -2.67
155      Verbal_production_Ln  sub-23     Basic -0.48   True -2.64 -2.72 -2.36
167      Verbal_production_Ln  sub-02  Advanced -0.41  False -1.89 -1.95 -2.17
169      Verbal_production_Ln  sub-04  Advanced -0.53   True -2.18 -2.25 -2.50
                        sheet     sub     grp     v      y     z    z0    zp
16   Reading_comprehension_L1  sub-09  Before  0.73   True  2.03  2.08  2.28
31   Reading_comprehension_L1  sub-16   After  0.53   True  2.11  2.17  1.77
43   Reading_comprehension_Ln  sub-01  Before -0.57  False -1.99 -2.04 -1.84
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; cat > ex3.py <<'E'
from ex2 import L
import pandas as pd,numpy as np
from scipy import stats
for drop25 in [0,1]:
  for rest in [0,1]:
    x=L('ds003542'); g=x.groupby(['sheet','grp']).v; z=((x.v-g.transform('mean'))/g.transform('std')).abs()
    y=x.y.copy()
    if drop25: y|=(z>2)
    if rest: y&=(z>2)
    x.loc[y,'v']=np.nan; m={k:q.v.dropna() for k,q in x.groupby('mod')}
    print(drop25,rest,{(a,b):(stats.mannwhitneyu(m[a],m[b]).statistic,float('%.2g'%stats.mannwhitneyu(m[a],m[b]).pvalue),float('%.2g'%stats.mannwhitneyu(m[a],m[b],alternative='less').pvalue),len(m[a]),len(m[b])) for a,b in [('Reading','Verbal'),('Speech','Verbal'),('Reading','Speech')]})
    for ex in [[],['sub-28','sub-29','sub-32'],['sub-28','sub-29'],['sub-29','sub-32'],['sub-28','sub-32'],['sub-07']]:
        q=x[~(x['sub'].isin(ex))]; m={k:t.v.dropna() for k,t in q.groupby('mod')}
        print('  ',ex,[(stats.mannwhitneyu(m[a],m[b]).statistic) for a,b in [('Reading','Verbal'),('Speech','Verbal'),('Reading','Speech')]])
E
python ex3.py | grep -v '^ *[0-9][0-9]* .*comp\|Verbal_prod\|^('
```

```
sheet     sub       grp     v      y     z    z0    zp
                        sheet     sub     grp     v      y     z    z0    zp
0 0 {('Reading', 'Verbal'): (np.float64(787.0), 1.3e-06, 6.6e-07, 56, 59), ('Speech', 'Verbal'): (np.float64(413.5), 3.6e-11, 1.8e-11, 52, 59), ('Reading', 'Speech'): (np.float64(1744.5), 0.077, 0.96, 56, 52)}
   [] [np.float64(787.0), np.float64(413.5), np.float64(1744.5)]
   ['sub-28', 'sub-29', 'sub-32'] [np.float64(719.5), np.float64(394.5), np.float64(1744.5)]
   ['sub-28', 'sub-29'] [np.float64(747.0), np.float64(402.5), np.float64(1744.5)]
   ['sub-29', 'sub-32'] [np.float64(736.5), np.float64(399.5), np.float64(1744.5)]
   ['sub-28', 'sub-32'] [np.float64(742.5), np.float64(400.5), np.float64(1744.5)]
   ['sub-07'] [np.float64(740.5), np.float64(380.0), np.float64(1744.5)]
0 1 {('Reading', 'Verbal'): (np.float64(787.0), 1.3e-06, 6.6e-07, 56, 59), ('Speech', 'Verbal'): (np.float64(419.0), 1.5e-11, 7.6e-12, 54, 59), ('Reading', 'Speech'): (np.float64(1831.5), 0.056, 0.97, 56, 54)}
   [] [np.float64(787.0), np.float64(419.0), np.float64(1831.5)]
   ['sub-28', 'sub-29', 'sub-32'] [np.float64(719.5), np.float64(400.0), np.float64(1831.5)]
   ['sub-28', 'sub-29'] [np.float64(747.0), np.float64(408.0), np.float64(1831.5)]
   ['sub-29', 'sub-32'] [np.float64(736.5), np.float64(405.0), np.float64(1831.5)]
   ['sub-28', 'sub-32'] [np.float64(742.5), np.float64(406.0), np.float64(1831.5)]
   ['sub-07'] [np.float64(740.5), np.float64(384.5), np.float64(1831.5)]
1 0 {('Reading', 'Verbal'): (np.float64(786.0), 2.1e-06, 1.1e-06, 55, 59), ('Speech', 'Verbal'): (np.float64(413.5), 3.6e-11, 1.8e-11, 52, 59), ('Reading', 'Speech'): (np.float64(1741.5), 0.053, 0.97, 55, 52)}
   [] [np.float64(786.0), np.float64(413.5), np.float64(1741.5)]
   ['sub-28', 'sub-29', 'sub-32'] [np.float64(718.5), np.float64(394.5), np.float64(1741.5)]
   ['sub-28', 'sub-29'] [np.float64(746.0), np.float64(402.5), np.float64(1741.5)]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; which Rscript; cd $TMPDIR && . v/bin/activate; cat > ex4.py <<'E'
import json,os,urllib.request,io,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy import stats
T=os.environ['TMPDIR']
def get(f):
    for i in range(6):
        try: return urllib.request.urlopen(f['urls'][0].replace(' ','%20'),timeout=60).read()
        except Exception as e: err=e
    raise err
out=[]
for d in ['ds003542','ds003545']:
    F=json.load(open(f'{T}/{d}.json'))
    P=pd.read_csv(io.BytesIO(get([f for f in F if f['filename']=='participants.tsv'][0])),sep='\t'); P.to_pickle(f'{T}/{d}_p.pkl')
    ev=[f for f in F if f['filename'].endswith('events.tsv')]
    print(d,len(ev),pd.Series(['_'.join(f['filename'].split('_')[1:]) for f in ev]).value_counts().to_dict())
    with ThreadPoolExecutor(8) as ex: B=list(ex.map(get,ev))
    for f,b in zip(ev,B):
        e=pd.read_csv(io.BytesIO(b),sep='\t'); e['file']=f['filename']; e['d']=d; e['id']=f['id']; out.append(e)
E=pd.concat(out); E.to_pickle(T+'/ev.pkl')
E
python ex4.py; cat > ex5.py <<'E'
import pandas as pd,os,numpy as np
from scipy import stats
T=os.environ['TMPDIR']
P=pd.read_pickle(T+'/ds003542_p.pkl'); s=P.participant_id.str[-2:].astype(int)
for nm,m in {'all':s>0,'29':~s.isin([8,28,29,32,34]),'32':~s.isin([8,34])}.items():
    q=P[m]; a=q[q.group=='basic'];b=q[q.group=='advanced']
    print(nm,len(a),len(b),{c:(round(a[c].mean(),2),round(a[c].std(),2),a[c].count(),round(b[c].mean(),2),round(b[c].std(),2),b[c].count(),stats.ttest_ind(a[c].dropna(),b[c].dropna(),equal_var=False)) for c in ['age','L1','Ln']},a.sex.value_counts().to_dict(),b.sex.value_counts().to_dict())
P=pd.read_pickle(T+'/ds003545_p.pkl'); s=P.participant_id.str[-2:].astype(int)
for nm,m in {'all':s>0,'21':~s.isin([18,22,24]),'19p':~s.isin([18,22,24,14,15]),'1-16':s<17,'1-12':s<13,'1-18':s<19}.items():
    q=P[m]; print(nm,len(q),q.describe().loc[['mean','std']].round(2).to_dict(),q.sex.value_counts().to_dict(),stats.ttest_rel(q['Ln_ses-01'],q['Ln_ses-02']),stats.ttest_rel(q['L1_ses-01'],q['L1_ses-02']))
E=pd.read_pickle(T+'/ev.pkl'); E['sub']=E.file.str[:6]; E['task']=E.file.str.extract('task-(\w+?)_'); E['ses']=E.file.str.extract('ses-(\d+)_'); E['run']=E.file.str.extract('run-(\d+)')
print(E.groupby(['d','task']).trial_type.value_counts().unstack()); print(E.correct.value_counts(dropna=False))
C=E[E.task.str.startswith('comp')]
print(C.groupby('d').apply(lambda e:e.groupby('file').size().value_counts().to_dict()))
for d in ['ds003542','ds003545']:
    c=C[(C.d==d)&C.trial_type.isin([1,2])]; print((c.pivot_table(index=['sub','ses'] if d=='ds003545' else 'sub',columns=['task','trial_type','run'],values='correct')*100).round(0).fillna(-1).astype(int).to_string())
E
python ex5.py 2>&1 | grep -v Warn
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; cat > ex6.py <<'E'
from ex2 import L
import pandas as pd,numpy as np
from scipy import stats
def trob(X,nu=5,maxit=100,tol=1e-6):
    n,p=X.shape; loc=X.mean(0); w=np.full(n,1+p/nu); w=w/1.0
    w=np.full(n,1.)*(1+p/nu)
    for _ in range(maxit):
        w0=w; D=X-loc; C=(D*w[:,None]).T@D/n   # placeholder matches MASS: sv of sqrt(w/sum(w))*X.
        s=np.sqrt(w/w.sum())[:,None]*D; Ci=np.linalg.inv(s.T@s)
        Q=np.einsum('ij,jk,ik->i',D,Ci,D); w=(1+p/nu)/(1+Q/nu); loc=(w[:,None]*X).sum(0)/w.sum()
        if np.all(abs(w-w0)<tol): break
    s=np.sqrt(w)[:,None]*(X-loc); return loc,(s.T@s)/w.sum()
def ang(C): v=np.linalg.eigh(C)[1][:,-1]; return np.degrees(np.arctan2(v[1],v[0]))%180
def jdd(A,B,r):
    e=[]; 
    for X in (A,B): e.append((X.mean(0),np.cov(X.T)) if r=='cov' else ((X.mean(0),trob(X)[1]) if r=='tC' else trob(X)))
    dist=np.linalg.norm(e[0][0]-e[1][0]); a=abs(ang(e[0][1])-ang(e[1][1])); a=min(a,180-a); return dist*a/90,dist,a
def ats(A,B,rank):
    X=np.vstack([A,B]); 
    if rank: X=np.apply_along_axis(stats.rankdata,0,X)
    a,b=X[:len(A)],X[len(A):]; S=[np.cov(q.T)/len(q) for q in (a,b)]; V=S[0]+S[1]; d=a.mean(0)-b.mean(0)
    F=d@d/np.trace(V); f1=np.trace(V)**2/np.trace(V@V); f2=np.trace(V)**2/sum(np.trace(s@s)/(len(q)-1) for s,q in zip(S,(a,b)))
    f2b=np.trace(V)**2/sum(np.trace(np.diag(np.diag(s))@np.diag(np.diag(s)))/(len(q)-1) for s,q in zip(S,(a,b)))
    return F,f1,f2,stats.f.sf(F,f1,f2)
def man(A,B):
    n1,n2=len(A),len(B); d=A.mean(0)-B.mean(0); S=((n1-1)*np.cov(A.T)+(n2-1)*np.cov(B.T))/(n1+n2-2)
    T2=n1*n2/(n1+n2)*d@np.linalg.solve(S,d); F=T2*(n1+n2-3)/(2*(n1+n2-2)); return F,2,n1+n2-3,stats.f.sf(F,2,n1+n2-3)
if __name__=='__main__':
  r=lambda t:tuple(float('%.3g'%v) for v in t)
  for d,g in [('ds003542',['Basic','Advanced']),('ds003545',['Before','After'])]:
   for mode in 'MRA':
    x=L(d); q=x.groupby(['sheet','grp']).v; z=((x.v-q.transform('mean'))/q.transform('std')).abs()
    if mode=='M': x.loc[x.y,'v']=np.nan
    if mode=='R': x.loc[z>2,'v']=np.nan
    w=x.pivot(index=['sub','grp','mod'],columns='lang',values='v').dropna().reset_index()
    P={(gg,m):w[(w.grp==gg)&(w['mod']==m)].set_index('sub')[['L1','Ln']] for gg in g for m in ['Reading','Speech','Verbal']}
    print('=====',d,mode)
    dist={}
    for nm in ['CvP','RvS']:
      js={}
      for gg in g:
        R,S,V=[P[gg,m] for m in ['Reading','Speech','Verbal']]
        A,B=(pd.concat([R,S]),V) if nm=='CvP' else (R,S)
        print(nm,gg,len(A),len(B),'man',r(man(A.values,B.values)),'ats',r(ats(A.values,B.values,0)),'rank',r(ats(A.values,B.values,1)))
        for k in ['cov','tC','t']: js[k,gg]=jdd(A.values,B.values,k); 
        D=np.linalg.norm(A.values[:,None]-B.values[None],axis=2)
        same=A.index.values[:,None]==B.index.values[None]
        A2=A.assign(m=(['R']*len(R)+['S']*len(S)) if nm=='CvP' else 'R')
        dist[nm,gg]=pd.DataFrame(dict(a=np.repeat(A.index.values+A2.m.values,len(B)),b=np.tile(B.index.values,len(A)),D=D.ravel(),same=same.ravel()))
      for k in ['cov','tC','t']:
        a,b=js[k,g[0]],js[k,g[1]]; print('  jdd',k,r(a),r(b),'pct %.1f'%(100*(b[0]-a[0])/a[0]),'ov-a %.1f'%(100*(a[0]-b[0])/a[0]),'ov-b %.1f'%(100*(a[0]-b[0])/(1-a[0])))
      a,b=dist[nm,g[0]],dist[nm,g[1]]
      for f in ['all','nosame','same']:
        p,q=[t if f=='all' else (t[~t.same] if f=='nosame' else t[t.same]) for t in (a,b)]
        if d=='ds003542':
          u=stats.mannwhitneyu(p.D,q.D); print('  dist',f,len(p),len(q),'U',u.statistic,'%.2g'%u.pvalue,'med',p.D.median().round(3),q.D.median().round(3),'mean',p.D.mean().round(3),q.D.mean().round(3))
        else:
          m=p.merge(q,on=['a','b']); s=stats.wilcoxon(m.D_x,m.D_y); dd=m.D_x-m.D_y; rk=stats.rankdata(abs(dd)); print('  dist',f,len(m),'V',rk[dd>0].sum(),'%.2g'%s.pvalue,'med',m.D_x.median().round(3),m.D_y.median().round(3),'meddiff',(-dd).median().round(3))
E
python ex6.py | sed -n '/=====/,$p'
```

```
Thu Dec 31 12:59:55 UTC 2026
ds003542 312 {'task-prodL1_run-1_events.tsv': 33, 'task-prodL1_run-2_events.tsv': 33, 'task-prodLn_run-1_events.tsv': 33, 'task-prodLn_run-2_events.tsv': 33, 'task-compL1_run-1_events.tsv': 30, 'task-compL1_run-2_events.tsv': 30, 'task-compL1_run-3_events.tsv': 30, 'task-compLn_run-1_events.tsv': 30, 'task-compLn_run-2_events.tsv': 30, 'task-compLn_run-3_events.tsv': 30}
ds003545 368 {'ses-02_task-compL1_run-1_events.tsv': 23, 'ses-02_task-compL1_run-2_events.tsv': 23, 'ses-02_task-compLn_run-1_events.tsv': 23, 'ses-02_task-compLn_run-2_events.tsv': 23, 'ses-02_task-prodL1_run-1_events.tsv': 23, 'ses-02_task-prodL1_run-2_events.tsv': 23, 'ses-02_task-prodLn_run-1_events.tsv': 23, 'ses-02_task-prodLn_run-2_events.tsv': 23, 'ses-01_task-compL1_run-1_events.tsv': 23, 'ses-01_task-compL1_run-2_events.tsv': 23, 'ses-01_task-compLn_run-1_events.tsv': 23, 'ses-01_task-compLn_run-2_events.tsv': 23, 'ses-01_task-prodL1_run-1_events.tsv': 23, 'ses-01_task-prodL1_run-2_events.tsv': 23, 'ses-01_task-prodLn_run-1_events.tsv': 23, 'ses-01_task-prodLn_run-2_events.tsv': 23}
  E=pd.read_pickle(T+'/ev.pkl'); E['sub']=E.file.str[:6]; E['task']=E.file.str.extract('task-(\w+?)_'); E['ses']=E.file.str.extract('ses-(\d+)_'); E['run']=E.file.str.extract('run-(\d+)')
  E=pd.read_pickle(T+'/ev.pkl'); E['sub']=E.file.str[:6]; E['task']=E.file.str.extract('task-(\w+?)_'); E['ses']=E.file.str.extract('ses-(\d+)_'); E['run']=E.file.str.extract('run-(\d+)')
  E=pd.read_pickle(T+'/ev.pkl'); E['sub']=E.file.str[:6]; E['task']=E.file.str.extract('task-(\w+?)_'); E['ses']=E.file.str.extract('ses-(\d+)_'); E['run']=E.file.str.extract('run-(\d+)')
all 18 16 {'age': (np.float64(44.17), np.float64(10.88), np.int64(18), np.float64(44.88), np.float64(10.44), np.int64(16), TtestResult(statistic=np.float64(-0.1935566560994785), pvalue=np.float64(0.8477543243302548), df=np.float64(31.794015953689254))), 'L1': (np.float64(99.43), np.float64(1.6), np.int64(14), np.float64(99.69), n
[... 112 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ex6.py", line 47, in <module>
    same=A.index.values[:,None]==B.index.values[None]
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arraylike.py", line 45, in __eq__
    return self._cmp_method(other, operator.eq)
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arrays/string_.py", line 1238, in _cmp_method
    ops.raise_if_2d(other)
    ~~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 56, in raise_if_2d
    raise NotImplementedError("can only perform ops with 1-d structures")
NotImplementedError: can only perform ops with 1-d structures
===== ds003542 M
CvP Basic 27 15 man (9.8, 2.0, 39.0, 0.000355) ats (13.5, 1.87, 61.8, 2.12e-05) rank (12.5, 1.83, 57.0, 5.11e-05)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; sed -i 's/same=A.index.values\[:,None\]==B.index.values\[None\]/same=np.asarray(A.index,dtype=object)[:,None]==np.asarray(B.index,dtype=object)[None]/; s/np.repeat(A.index.values+A2.m.values,len(B))/np.repeat(np.array([i+k for i,k in zip(A.index,A2.m)],dtype=object),len(B))/; s/np.tile(B.index.values,len(A))/np.tile(np.asarray(B.index,dtype=object),len(A))/' ex6.py
(time timeout 100 python ex6.py > ex6.out 2>&1) & 
cat > ex7.py <<'E'
import pandas as pd,os,numpy as np,warnings; warnings.filterwarnings('ignore')
from scipy import stats
T=os.environ['TMPDIR']
E=pd.read_pickle(T+'/ev.pkl'); E['sub']=E.file.str[:6]; E['lang']=E.file.str.extract(r'task-comp(\w\w)_')[0]; E['ses']=E.file.str.extract(r'ses-(\d+)_')[0].fillna('x'); E['run']=E.file.str.extract(r'run-(\d+)')[0]
E=E[E.lang.notna()&E.trial_type.isin([1,2])]
g=pd.read_pickle(T+'/ds003542_p.pkl').set_index('participant_id').group
def eff(D,grp=None):  # 1-df effect
    return stats.ttest_1samp(D,0)
for drop0 in [0,1]:
  q=E.copy(); 
  if drop0: q=q[q.groupby(['file']).correct.transform('sum')>0]
  a=q.groupby(['d','sub','ses','lang','trial_type']).correct.mean().unstack(['lang','trial_type'])
  x=a.loc['ds003542'].droplevel('ses').dropna()
  for nm,ex in {'all':[],'-28':['sub-28'],'-28-07':['sub-28','sub-07'],'-28-26':['sub-28','sub-26'],'-28-07-26':['sub-28','sub-07','sub-26']}.items():
    y=x.drop(ex,errors='ignore'); L=y.T.groupby(level=0).mean().T; d=L.Ln-L.L1; b=[g[i]=='basic' for i in y.index]; b=np.array(b)
    t=stats.ttest_ind(d[~b],d[b]); w=stats.ttest_ind(L.Ln[~b],L.Ln[b],equal_var=False,alternative='greater'); w1=stats.ttest_ind(L.L1[~b],L.L1[b],equal_var=False)
    print(drop0,nm,b.sum(),(~b).sum(),'F',round(t.statistic**2,2),len(y)-2,'%.2g'%t.pvalue,'Ln',np.round((w.statistic,w.df,w.pvalue),4),'L1',np.round((w1.statistic,w1.df,w1.pvalue),4),L[b].mean().round(3).to_dict(),L[~b].mean().round(3).to_dict())
  x=a.loc['ds003545'].unstack('ses').dropna()
  P19=[s for s in x.index if s not in ('sub-14','sub-15','sub-18','sub-22','sub-24')]
  for nm,ids in {'all':list(x.index),'19':P19,'19-13':[s for s in P19 if s!='sub-13'],'21':P19+['sub-14','sub-15']}.items():
    y=x.loc[ids]; l=y.T.groupby(level=0).mean().T; m=y.T.groupby(level=1).mean().T
    A=stats.ttest_rel(l.L1,l.Ln);B=stats.ttest_rel(m[1],m[2]); print(drop0,nm,len(y),'Lang F',round(A.statistic**2,2),'%.2g'%A.pvalue,'Mod F',round(B.statistic**2,2),'%.2g'%B.pvalue,l.mean().round(3).to_dict(),m.mean().round(3).to_dict())
E
python ex7.py; wait; cat ex6.out
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/_external/array_api_compat/common/_aliases.py", line 649, in finfo
    return xp.finfo(type_)
           ~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/getlimits.py", line 227, in __new__
    obj = object.__new__(cls)._init(dtype)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/getlimits.py", line 237, in _init
    _populate_finfo_constants(self, self.dtype)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
ValueError: data type dtype('O') not compatible with finfo

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/claude-1001/ex7.py", line 16, in <module>
    t=stats.ttest_ind(d[~b],d[b]); w=stats.ttest_ind(L.Ln[~b],L.Ln[b],equal_var=False,alternative='greater'); w1=stats.ttest_ind(L.L1[~b],L.L1[b],equal_var=False)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py", line 601, in axis_nan_policy_wrapper
    res = hypotest_fun_out(*samples, **kwds)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/stats/_stats_py.py", line 6817, in ttest_ind
    v1 = _var(a, axis, ddof=1, xp=xp)
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; python - <<'E'
import json,os,collections
T=os.environ['TMPDIR']; A={}
for d in ['ds003542','ds003545']:
    F=json.load(open(f'{T}/{d}.json')); c=collections.defaultdict(list)
    for f in F:
        A.setdefault(f['id'],[]).append(d+'/'+f['filename'])
        if f['filename'].startswith('sub-'): c[f['filename'][:6]].append(f['filename'].split('/')[-1])
    n={s:len(v) for s,v in c.items()}; print(d,n)
    for s,v in c.items():
        if len(v)<max(n.values()): print(s,collections.Counter(('_'.join(x.split('_')[1:-2]),x.split('_')[-1]) for x in v if 'nii' in x or 'events.tsv' in x))
    print(sorted({f['filename'].rsplit('.',1)[-1] for f in F}))
for k,v in A.items():
    if len(v)>1 and not v[0].endswith('.json') : print(k[:40],v[:6],len(v))
E
mkdir -p ~/x 2>/dev/null; cd  sed -n 1,60p tools/entry.py; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])"; ls questions/adams-2017.yaml && head -40 questions/adams-2017.yaml
```

```
ds003542 {'sub-34': 6, 'sub-33': 42, 'sub-32': 30, 'sub-31': 42, 'sub-30': 42, 'sub-29': 18, 'sub-28': 42, 'sub-27': 42, 'sub-26': 42, 'sub-25': 42, 'sub-24': 42, 'sub-23': 42, 'sub-22': 42, 'sub-21': 42, 'sub-20': 42, 'sub-19': 42, 'sub-18': 42, 'sub-17': 42, 'sub-16': 42, 'sub-15': 42, 'sub-14': 42, 'sub-13': 42, 'sub-12': 42, 'sub-11': 42, 'sub-10': 42, 'sub-09': 42, 'sub-08': 18, 'sub-07': 42, 'sub-06': 42, 'sub-05': 42, 'sub-04': 42, 'sub-03': 42, 'sub-02': 42, 'sub-01': 42}
sub-34 Counter({('task-prodL1', 'bold.nii.gz'): 2, ('', 'T1w.nii.gz'): 1})
sub-32 Counter({('task-compL1', 'bold.nii.gz'): 3, ('task-compLn', 'bold.nii.gz'): 3, ('task-prodL1', 'bold.nii.gz'): 2, ('task-prodL1', 'events.tsv'): 2, ('task-prodLn', 'bold.nii.gz'): 2, ('task-prodLn', 'events.tsv'): 2, ('', 'T1w.nii.gz'): 1})
sub-29 Counter({('task-prodL1', 'bold.nii.gz'): 2, ('task-prodL1', 'events.tsv'): 2, ('task-prodLn', 'bold.nii.gz'): 2, ('task-prodLn', 'events.tsv'): 2, ('', 'T1w.nii.gz'): 1})
sub-08 Counter({('task-prodL1', 'bold.nii.gz'): 2, ('task-prodL1', 'events.tsv'): 2, ('task-prodLn', 'bold.nii.gz'): 2, ('task-prodLn', 'events.tsv'): 2, ('', 'T1w.nii.gz'): 1})
['README', 'bidsignore', 'datalad/config', 'derivatives/README', 'gitattributes', 'gz', 'hdr', 'img', 'json', 'tsv', 'xlsx']
ds003545 {'sub-24': 20, 'sub-23': 64, 'sub-22': 68, 'sub-21': 62, 'sub-20': 68, 'sub-19': 68, 'sub-18': 68, 'sub-17': 60, 'sub-16': 68, 'sub-15': 64, 'sub-14': 68, 'sub-13': 68, 'sub-12': 68, 'sub-11': 68, 'sub-10': 68, 'sub-09': 68, 'sub-08': 68, 'sub-07': 68, 'sub-06': 68, 'sub-05': 68, 'sub-04': 68, 'sub-03': 68, 'sub-02': 68, 'sub-01': 68}
sub-24 Counter({('', 'T1w.nii.gz'): 2, ('ses-01_task-compL1', 'bold.nii.gz'): 2, ('ses-01_task-compLn', 'bold.nii.gz'): 2, ('ses-01_task-prodL1', 'bold.nii.gz'): 2, ('ses-01_task-prodLn', 'bold.nii.gz'): 2})
sub-23 Counter({('ses-02_task-compL1', 'bold.nii.gz'): 2, ('ses-02_task-compL1', 'events.tsv'): 2, ('ses-02_task-compLn', 'bold.nii.gz'): 2, ('ses-02_task-co
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; python - <<'E'
import pandas as pd,os
E=pd.read_pickle(os.environ['TMPDIR']+'/ev.pkl')
g=E.groupby('file').size()
for f in ['ds','x']: pass
q=E[E.file.str.contains('sub-16_task-compL1_run-3')]; print(q.head(4))
k=E[E.file.str.contains('prodLn|prodL1')].groupby(['d','file']).size(); print(k.groupby('d').value_counts()); print(k[k<30])
c=E[E.file.str.contains('task-comp')].groupby(['d','file']).agg(n=('onset','size'),types=('trial_type',lambda s:s.isna().sum()),c=('correct','sum'),mx=('onset','max')); print(c[(c.n!=51)|(c.types>0)|(c.mx>345)]); print(E[E.file.str.contains('task-comp')].duration.value_counts())
print(sorted(E[E.d=='ds003542'][E.file.str.contains('compL1')].file.str[:6].unique()))
print(c[c.c<5])
for s in ['sub-28','sub-26']: print(E[E.file.str.contains(s+'_task-compLn')].groupby(['file','trial_type']).correct.sum().unstack())
E
mkdir -p entries/gurunandan-2020; cat > entries/gurunandan-2020/laterality.py <<'E'
"""Loading and measures for OPENNEURO:ds003542 and OPENNEURO:ds003545 (Gurunandan et al. 2020).

Files are read into memory from the pinned snapshots; nothing is written to disk.

Where each choice comes from:

- The laterality indices (LIs) are the authors' own, in derivatives/JNeuro_LI_data_experiment*.xlsx
  (claims file, block LI: deposited LIs are the paper's own measure).
- Which LIs are left out: derivatives/README of both datasets, "Outlier values (>2SD) are marked in
  yellow. These were excluded from analyses and figures." The paper does not mention this. The
  selections of `select` are the ways it can be read.
- `mann_whitney`, `signed_rank`, `cohen_q`, `ldi`, `jdd`, `distances`, `manova`: the claims file's
  blocks MODTEST, CORR, LDI, JDD, SEPARATION and MANOVA, which cite the paper's Methods and Results.
- `ats`: reading (b) of block MANOVA, an ANOVA-type statistic with approximated degrees of freedom.
  The formula is the two-sample statistic of Brunner, Dette and Munk with estimated degrees of
  freedom, on the values or on their ranks. The paper names no such test; this is an assumption
  about what its fractional degrees of freedom mean.
- `robust_scatter`: reading (b) of block JDD, a multivariate t fit with 5 degrees of freedom, the
  value ggplot2's stat_ellipse uses. The iteration is the usual one for that fit.
"""

import io
import json
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

VERSION = "1.0.0"
EXPERIMENTS = {"I": "ds003542", "II": "ds003545"}
LEVELS = {"I": ("Basic", "Advanced"), "II": ("Before", "After")}
MODALITIES = ("Reading", "Speech", "Production")
SELECTIONS = {
    "marked": "yellow values out (derivatives/README)",
    "marked+rule": "yellow values out, and any other value beyond 2 SD of its cell",
    "rule": "only values beyond 2 SD of their cell out, whatever the marks",
    "all": "every deposited value kept",
    "final": "yellow values out, and only the subjects of the paper's final sample",
}


def _open(request, tries=6):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=60) as reply:
                return reply.read()
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def list_files(dataset):
    """Files of the pinned snapshot, as a table with filename, size, id and url."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (dataset, VERSION))
    request = urllib.request.Request(
        "https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "python-urllib"})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    table = pd.DataFrame([f for f in files if not f["directory"]])
    table["url"] = [u[0] for u in table.urls]
    return table.set_index("filename")[["size", "id", "url"]]


def read_bytes(files, name):
    return _open(urllib.parse.quote(files.url[name], safe=":/?&=%"))


def read_tsv(files, name):
    table = pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t")
    for column in table.columns:
        if table[column].dtype == object or str(table[column].dtype).startswith("str"):
            table[column] = table[column].str.strip()
    return table


def read_li(files, experiment):
    """Every row of the LI workbook, with whether its value is marked yellow."""
    name = f"derivatives/JNeuro_LI_data_experiment{ {'I': 1, 'II': 2}[experiment] }.xlsx"
    book = openpyxl.load_workbook(io.BytesIO(read_bytes(files, name)), data_only=True)
    rows = []
    for sheet in book:
        modality = {"Reading": "Reading", "Speech": "Speech", "Verbal": "Production"}[sheet.title.split("_")[0]]
        for cells in sheet.iter_rows(min_row=2):
            subject, level, value = (c.value for c in cells[1:4])
            if not subject:
                continue
            fill = cells[3].fill
            yellow = fill.fill_type == "solid" and str(fill.fgColor.rgb) == "FFFFEB9C"
            number = value if isinstance(value, (int, float)) else np.nan
            rows.append((subject, level, modality, sheet.title[-2:], number, yellow,
                         value if isinstance(value, str) else ""))
    table = pd.DataFrame(rows, columns=["subject", "level", "modality", "language", "li", "marked", "text"])
    cell = table.groupby(["level", "modality", "language"]).li
    table["z"] = (table.li - cell.transform("mean")) / cell.transform("std")
    return table


def read_events(files, pattern):
    names = [n for n in files.index if n.endswith("_events.tsv") and pattern in n]
    with ThreadPoolExecutor(16) as pool:
        tables = list(pool.map(lambda n: read_tsv(files, n), names))
    for name, table in zip(names, tables):
        parts = dict(p.split("-", 1) for p in name.split("/")[-1].split("_") if "-" in p)
        table["file"], table["subject"] = name, "sub-" + parts["sub"]
        table["session"], table["task"], table["run"] = parts.get("ses", ""), parts["task"], parts["run"]
    return pd.concat(tables, ignore_index=True)


def select(table, how, final):
    out = table.copy()
    beyond = out.z.abs() > 2
    drop = {"marked": out.marked, "marked+rule": out.marked | beyond, "rule": beyond,
            "all": out.marked & False, "final": out.marked | ~out.subject.isin(final)}[how]
    out.loc[drop, "li"] = np.nan
    return out


def wide(table):
    """One row per subject, level and modality with both LIs present."""
    return (table.pivot(index=["subject", "level", "modality"], columns="language", values="li")
            .dropna().reset_index())


def mann_whitney(x, y):
    r = stats.mannwhitneyu(x, y, alternative="two-sided")
    return float(r.statistic), float(r.pvalue)


def signed_rank(x, y):
    """V, the sum of the ranks of positive x - y, with the two-sided p."""
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[d != 0]
    return float(stats.rankdata(np.abs(d))[d > 0].sum()), float(stats.wilcoxon(d).pvalue)


def modality_tests(table, a, b):
    """Block MODTEST: (a) signed rank on pairs matched on subject, language and level, (b) rank sum."""
    x, y = table[table.modality == a], table[table.modality == b]
    pairs = x.merge(y, on=["subject", "level", "language"]).dropna(subset=["li_x", "li_y"])
    v, pv = signed_rank(pairs.li_x, pairs.li_y)
    x, y = x.li.dropna(), y.li.dropna()
    w, pw = mann_whitney(x, y)
    return {"pair": f"{a} v {b}", "V": v, "p_signed": pv, "pairs": len(pairs), "W": w, "p_ranksum": pw,
            "n": f"{len(x)}/{len(y)}", "median_1": x.median(), "median_2": y.median()}


def cohen_q(r1, r2):
    return float(np.arctanh(r1) - np.arctanh(r2))


def ldi(pairs):
    """Block LDI; an LI of exactly 0 counts as the same side."""
    difference = (pairs.L1 - pairs.Ln).abs()
    return difference * np.where(pairs.L1 * pairs.Ln < 0, 1, -1)


def pooled_sd(x, y):
    return np.sqrt(((len(x) - 1) * x.var() + (len(y) - 1) * y.var()) / (len(x) + len(y) - 2))


def size(value, reading):
    """Block SIZE for q; for d divide by its own benchmarks with `size_d`."""
    bounds = {"a": (0.3, 0.5), "b": (0.2, 0.4)}[reading]
    return "small" if abs(value) < bounds[0] else "medium" if abs(value) < bounds[1] else "large"


def size_d(value, reading):
    bounds = {"a": (0.5, 0.8), "b": (0.35, 0.65)}[reading]
    return "small" if abs(value) < bounds[0] else "medium" if abs(value) < bounds[1] else "large"


def manova(x, y):
    """One-way MANOVA of two groups (exact F of Hotelling's T2)."""
    n, m, p = len(x), len(y), x.shape[1]
    pooled = ((n - 1) * np.cov(x.T) + (m - 1) * np.cov(y.T)) / (n + m - 2)
    d = x.mean(0) - y.mean(0)
    t2 = n * m / (n + m) * d @ np.linalg.solve(pooled, d)
    f, f2 = t2 * (n + m - p - 1) / (p * (n + m - 2)), n + m - p - 1
    return f, float(p), float(f2), float(stats.f.sf(f, p, f2))


def ats(x, y, ranks):
    """ANOVA-type statistic of two groups, on values or on ranks over both groups."""
    if ranks:
        both = np.apply_along_axis(stats.rankdata, 0, np.vstack([x, y]))
        x, y = both[:len(x)], both[len(x):]
    parts = [np.cov(q.T) / len(q) for q in (x, y)]
    total, d = parts[0] + parts[1], x.mean(0) - y.mean(0)
    f, trace2 = d @ d / np.trace(total), np.trace(total) ** 2
    f1 = trace2 / np.trace(total @ total)
    f2 = trace2 / sum(np.trace(s @ s) / (len(q) - 1) for s, q in zip(parts, (x, y)))
    return float(f), float(f1), float(f2), float(stats.f.sf(f, f1, f2))


def robust_scatter(x, df=5, tolerance=1e-8, iterations=500):
    n, p = x.shape
    centre, weight = x.mean(0), np.ones(n)
    for _ in range(iterations):
        before, d = weight, x - centre
        scatter = (d * weight[:, None]).T @ d / weight.sum()
        distance = np.einsum("ij,jk,ik->i", d, np.linalg.inv(scatter), d)
        weight = (df + p) / (df + distance)
        centre = weight @ x / weight.sum()
        if np.all(np.abs(weight - before) < tolerance):
            break
    d = x - centre
    return (d * weight[:, None]).T @ d / n


def axis_angle(scatter):
    major = np.linalg.eigh(scatter)[1][:, -1]
    return np.degrees(np.arctan2(major[1], major[0])) % 180


def jdd(x, y, robust):
    """Block JDD: index, distance between the group means, acute angle between the major axes."""
    fit = robust_scatter if robust else (lambda q: np.cov(q.T))
    distance = float(np.linalg.norm(x.mean(0) - y.mean(0)))
    angle = abs(axis_angle(fit(x)) - axis_angle(fit(y)))
    angle = float(min(angle, 180 - angle))
    return distance * angle / 90, distance, angle


def clouds(pairs, level, comparison):
    """The two sets of (L1, Ln) points that Figure 5 compares, with the subject and modality of each."""
    q = pairs[pairs.level == level]
    first = ["Reading", "Speech"] if comparison == "comprehension-production" else ["Reading"]
    second = "Production" if comparison == "comprehension-production" else "Speech"
    return q[q.modality.isin(first)], q[q.modality == second]


def distances(a, b):
    """Block SEPARATION: distance of every point of one modality to every point of the other."""
    d = np.linalg.norm(a[["L1", "Ln"]].to_numpy()[:, None] - b[["L1", "Ln"]].to_numpy()[None], axis=2)
    i, j = np.indices(d.shape)
    return pd.DataFrame({
        "one": (a.subject + a.modality).to_numpy(dtype=object)[i.ravel()],
        "other": b.subject.to_numpy(dtype=object)[j.ravel()],
        "same": (a.subject.to_numpy(dtype=object)[i.ravel()] == b.subject.to_numpy(dtype=object)[j.ravel()]),
        "distance": d.ravel()})
E
cat claims/x 2>/dev/null; date -u
```

```
<stdin>:8: UserWarning: Boolean Series key will be reindexed to match DataFrame index.
Empty DataFrame
Columns: [onset, duration, trial_type, correct, file, d, id]
Index: []
d           
ds003542  37    110
          38     22
ds003545  37    183
          24      1
Name: count, dtype: int64
d         file                                                         
ds003545  sub-08/ses-02/func/sub-08_ses-02_task-prodLn_run-1_events.tsv    24
dtype: int64
                                                           n  ...        mx
d        file                                                 ...          
ds003542 sub-25/func/sub-25_task-compLn_run-1_events.tsv  51  ...  352.0058

[1 rows x 4 columns]
duration
2     17424
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate; python - <<'E'
import json,os,io,urllib.request,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
T=os.environ['TMPDIR']
F=json.load(open(T+'/ds003545.json'))
fs=[f for f in F if f['filename'].endswith('compL1_run-1_bold.json') or f['filename'].endswith('T1w.json')]
def g(f):
    j=json.loads(urllib.request.urlopen(f['urls'][0],timeout=60).read()); return f['filename'].split('/')[-1],j.get('ManufacturersModelName'),j.get('RepetitionTime'),j.get('EchoTime')
with ThreadPoolExecutor(16) as ex: r=list(ex.map(g,fs))
print(pd.DataFrame(r).assign(s=lambda d:d[0].str[:13]).pivot_table(index='s',values=1,aggfunc=lambda s:'|'.join(sorted(set(s)))).to_string())
E=pd.read_pickle(T+'/ev.pkl')
P=E[E.file.str.contains('prodL')]; S={}
for f,q in P.groupby('file'):S[f]=(tuple(q.trial_type),q.onset.values)
fl=sorted(S); 
import itertools
rows=[]
for a,b in itertools.combinations(fl,2):
    if a[:6]!=b[:6] and S[a][0]==S[b][0] and len(S[a][1])==len(S[b][1]): rows.append((np.abs(S[a][1]-S[b][1]).max(),a.split('/')[-1],b.split('/')[-1]))
rows.sort(); print(len(rows)); print(*rows[:12],sep='\n'); print(np.percentile([r[0] for r in rows],[1,10,50,90]))
E
```

```
1
s                        
sub-01_ses-01     TrioTim
sub-01_ses-02     TrioTim
sub-02_ses-01     TrioTim
sub-02_ses-02     TrioTim
sub-03_ses-01     TrioTim
sub-03_ses-02     TrioTim
sub-04_ses-01     TrioTim
sub-04_ses-02     TrioTim
sub-05_ses-01     TrioTim
sub-05_ses-02     TrioTim
sub-06_ses-01     TrioTim
sub-06_ses-02     TrioTim
sub-07_ses-01     TrioTim
sub-07_ses-02     TrioTim
sub-08_ses-01     TrioTim
sub-08_ses-02     TrioTim
sub-09_ses-01     TrioTim
sub-09_ses-02     TrioTim
[... 45 more lines not kept]
```

**Agent**

The analysis is fast and involves no random draws, so I'm writing the notebook now.

**Agent calls Bash**

```bash
cd entries/gurunandan-2020 && cat > $TMPDIR/build.py <<'PY'
import nbformat, sys, json, os, yaml
from nbformat.v4 import new_notebook, new_markdown_cell as M, new_code_cell as C
R=json.load(open(os.environ['TMPDIR']+'/results.json')) if os.path.exists(os.environ['TMPDIR']+'/results.json') else {}
claims={c['id']:c for c in yaml.safe_load(open('../../claims/gurunandan-2020.yaml'))['claims']}
cells=[]
def md(t): cells.append(M(t.strip('\n')))
def code(t,*tags): 
    c=C(t.strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(i,t,intro=''):
    md(f"## {i}\n\n> {' '.join(claims[i]['statement'].split())}\n\n{intro}".rstrip())
    code(t,'claim:'+i)
    if i in R: md('**Result: '+R[i])
exec(open(os.environ['TMPDIR']+'/cells.py').read())
nb=new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbformat.write(nb,'reproduce_gurunandan_2020.ipynb')
PY
cat > $TMPDIR/cells.py <<'PY'
md(R.get('_header','# Header'))
code('''
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import laterality as lat

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
pd.set_option("display.float_format", lambda v: f"{v:.4g}")

# OPENNEURO:ds003542 (Experiment I) and OPENNEURO:ds003545 (Experiment II), both snapshot 1.0.0
files = {e: lat.list_files(d) for e, d in lat.EXPERIMENTS.items()}
people = {e: lat.read_tsv(files[e], "participants.tsv").set_index("participant_id") for e in files}
deposited = {e: lat.read_li(files[e], e) for e in files}
events = {e: lat.read_events(files[e], "task-comp") for e in files}
for e in files:
    print(f"Experiment {e}, {lat.EXPERIMENTS[e]} version {lat.VERSION}: {len(files[e])} files, "
          f"{len(people[e])} participants, {len(deposited[e])} LI rows, "
          f"{events[e].file.nunique()} comprehension events files")
''')
md('''
## Data check

What was loaded, and each check of the metadata against the values.
''')
code('''
for e in files:
    li = deposited[e]
    print(f"\\nExperiment {e}. LI values per cell (n, mean, SD, min, max; scale +1 left to -1 right)")
    print(li.groupby(["modality", "language", "level"]).li.agg(["count", "mean", "std", "min", "max"]).to_string())
    print("Rows without a value:", li[li.li.isna()][["subject", "level", "modality", "language", "text"]].values.tolist())
    print("LIs of exactly 0:", int((li.li == 0).sum()), "; every LI within [-1, 1]:", bool(li.li.dropna().abs().le(1).all()))
    unknown = set(li.subject) - set(people[e].index)
    print("LI subjects missing from participants.tsv:", sorted(unknown))
labels = deposited["I"].drop_duplicates("subject").set_index("subject").level.str.lower()
print("\\nGroup labels of the LI workbook and participants.tsv agree:",
      bool((people["I"].group.reindex(labels.index) == labels).all()))
''', 'sanity')
code('''
# Which subjects have LIs, and the paper's final samples (29 and 19).
subjects = {(e, m): set(deposited[e][deposited[e].modality == m].subject) for e in files for m in lat.MODALITIES}
for key, value in subjects.items():
    print(key, len(value), "subjects; not in it:", sorted(set(people[key[0]].index) - value))
final = {"I": sorted(subjects["I", "Reading"]), "II": sorted(subjects["II", "Production"])}
print("\\nExperiment I, subjects with comprehension LI rows:", people["I"].loc[final["I"]].group.value_counts().to_dict(),
      "(paper: 14 basic, 15 advanced)")
two = people["II"].loc[final["II"]]
print("Experiment II, subjects with production LI rows:", len(two), two.sex.value_counts().to_dict(), "(paper: 19, 16 F and 3 M)")
print("  their Ln before, L1 before, L1 after, mean (SD):",
      [f"{two[c].mean():.2f} ({two[c].std():.2f})" for c in ["Ln_ses-01", "L1_ses-01", "L1_ses-02"]],
      "(Table 1: 58.00 (11.73), 99.11 (1.49), 99.26 (1.15))")
''', 'sanity')
code('''
# The comprehension events: what is in them, and trials per run.
for e in files:
    ev = events[e]
    print(f"Experiment {e}: columns", [c for c in ev.columns[:4]], "; rows per file", ev.groupby("file").size().value_counts().to_dict())
    print("  trials per run by trial_type (1 printed, 2 spoken, 3 rest, 4 'irrelevant'):",
          ev.groupby("trial_type").size().div(ev.file.nunique()).round(2).to_dict())
    print("  last onset (s):", round(ev.onset.max(), 1), "; run length 186 volumes x 2 s = 372 s")
# The mask is said to hold bilateral regions: voxels on each side of the midline.
import struct
header, image = (lat.read_bytes(files["I"], f"derivatives/mask/language.{x}") for x in ("hdr", "img"))
shape, kind, size = struct.unpack("<3h", header[42:48]), *struct.unpack("<2h", header[70:74])
mask = np.frombuffer(image, {2: "u1", 4: "<i2", 8: "<i4", 16: "<f4", 64: "<f8"}[kind])[:np.prod(shape)].reshape(shape, order="F") > 0
half = shape[0] // 2
print("\\nMask", shape, "voxels on each side of the middle plane:", int(mask[:half].sum()), int(mask[half + 1:].sum()),
      "; same mask in both datasets:", files["I"].id["derivatives/mask/language.img"] == files["II"].id["derivatives/mask/language.img"])
''', 'sanity')
md(R.get('_check','')) if R.get('_check') else None
md('''
### Problems in the data

Each cell shows one problem and stands on its own after the loading cell.
''')
code('''
table = lat.read_tsv(files["II"], "participants.tsv")[["participant_id", "Ln_ses-01", "Ln_ses-02"]]
print(table.T.to_string(header=False))
last = table[table.participant_id >= "sub-17"]
print("\\nLn_ses-02 of sub-17 to sub-24:", last["Ln_ses-02"].tolist(), "; Ln_ses-01 of the same subjects:", last["Ln_ses-01"].tolist())
print("Longest run of one value in Ln_ses-01:", 2 if (table["Ln_ses-01"].diff() == 0).any() else 1)
print("Mean change, sub-01 to sub-16:", (table["Ln_ses-02"] - table["Ln_ses-01"])[:16].mean(), "; sub-17 to sub-24:",
      (table["Ln_ses-02"] - table["Ln_ses-01"])[16:].mean())
''', 'finding-ln-after-repeated')
code('''
for e, runs in {"I": 10, "II": 16}.items():
    names = pd.Series(files[e].index)
    for kind in ("_bold.nii.gz", "_events.tsv"):
        have = names[names.str.endswith(kind)]
        count = have.str[:6].value_counts().reindex(people[e].index, fill_value=0)
        print(f"Experiment {e}, {kind}: subjects with fewer than {runs} files:", count[count < runs].to_dict())
have = set(files["II"].index)
gone = [f"{s} ses-0{n} {t} run-{r}" for s in final["II"] + ["sub-14", "sub-15"] for n in (1, 2) for t in ("compL1", "compLn", "prodL1", "prodLn")
        for r in (1, 2) if f"{s}/ses-0{n}/func/{s}_ses-0{n}_task-{t}_run-{r}_bold.nii.gz" not in have]
print("\\nExperiment II, images missing for subjects who have LIs:", gone)
print("Experiment I, sub-16 compL1 run-3 events present:", "sub-16/func/sub-16_task-compL1_run-3_events.tsv" in files["I"].index)
short = lat.read_events(files["II"], "sub-08_ses-02_task-prodLn")
print("Experiment II, sub-08 ses-02 prodLn, rows per run:", short.groupby("run").size().to_dict())
''', 'finding-missing-files')
code('''
for e in files:
    li = deposited[e]
    beyond = li.z.abs() > 2
    print(f"Experiment {e}: marked {int(li.marked.sum())}, beyond 2 SD of their level x modality x language cell {int(beyond.sum())}")
    print(li[beyond != li.marked][["subject", "level", "modality", "language", "li", "z", "marked"]].to_string(index=False), "\\n")
''', 'finding-outlier-marks')
code('''
for e in files:
    names = pd.Series(files[e].index)
    columns = [c for c in events[e].columns if c not in ("file", "subject", "session", "task", "run")]
    production = lat.read_events(files[e], "sub-01_ses-01_task-prodL1_run-1" if e == "II" else "sub-01_task-prodL1_run-1")
    print(f"Experiment {e}: comprehension events columns {columns}; production events columns {list(production.columns[:3])}")
    print("  files that could hold behaviour (beh, scores, audio):", names[names.str.contains(r"_beh|fluen|response|\\\\.wav|sourcedata")].tolist())
    print("  participants.tsv columns:", list(people[e].columns))
''', 'finding-no-response-times')
code('''
for e in files:
    trials = events[e][events[e].trial_type.isin([1, 2])]
    right = trials.groupby(["subject", "session", "task", "run", "trial_type"]).correct.agg(["sum", "size"])
    print(f"Experiment {e}: blocks of one modality in one run without a single correct response:")
    print(right[right["sum"] == 0].reset_index().to_string(index=False))
''', 'finding-responses-not-recorded')
code('''
one, two = people["I"], people["II"]
print("Experiment II age:", two.age.value_counts().to_dict(), "mean", round(two.age.mean(), 2), "; final sample", round(two.loc[final["II"]].age.mean(), 2),
      f"({two.loc[final['II']].age.std():.2f})", "(paper 17.2 (0.6))")
sample = one.loc[final["I"]]
print("Experiment I, final sample, sex by group:", sample.groupby("group").sex.value_counts().to_dict(), "(paper: basic 7 F 7 M, advanced 8 F 7 M)")
print("Experiment I, final sample, age by group:", sample.groupby("group").age.agg(["mean", "std"]).round(2).to_dict("index"), "(paper 42.9 (10.1), 44.5 (10.5))")
print("Columns that could mark the final sample:", [c for e in people for c in people[e].columns if re.search("incl|excl|motion|sample", c)])
import json
levels = json.loads(lat.read_bytes(files["I"], "participants.json"))["group"]["Levels"]
print("participants.json, group:", levels, "(paper: A2 and C1)")
''', 'finding-participants')
code('''
sidecars = [n for n in files["II"].index if n.endswith("task-compL1_run-1_bold.json")]
models = pd.Series({n.split("/")[-1][:13]: json.loads(lat.read_bytes(files["II"], n))["ManufacturersModelName"] for n in sidecars})
print("Scanner in the image sidecars, sessions:", models.value_counts().to_dict())
prisma = sorted({k[:6] for k, v in models.items() if "Prisma" in v})
print("Subjects scanned on the Prisma:", len(prisma), prisma, "; in the final sample:", len(set(prisma) & set(final["II"])))
print("participants.tsv scanner_model agrees:", set(people["II"].index[people["II"].scanner_model == 2]) == set(prisma))
''', 'finding-scanner')
md('''
## Which laterality indices are used

The README in `derivatives/` of both datasets says that values beyond 2 SD, marked yellow, "were
excluded from analyses and figures". The paper does not mention an exclusion. The main analysis
follows the README and the marks (`marked`). Four other selections are run for every claim, so that
its dependence on this choice is visible. The tables below print the outcome that each claim's
criterion gives under each selection.
''')
code('''
chosen = {how: {e: lat.select(deposited[e], how, final[e]) for e in files} for how in lat.SELECTIONS}
points = {how: {e: lat.wide(chosen[how][e]).assign(ldi=lambda t: lat.ldi(t), absolute=lambda t: (t.L1 - t.Ln).abs())
                for e in files} for how in lat.SELECTIONS}
for how, text in lat.SELECTIONS.items():
    print(f"{how:12s} {text}")
    for e in files:
        n = chosen[how][e].groupby("modality").li.count().reindex(lat.MODALITIES)
        p = points[how][e].groupby(["modality", "level"]).size()
        print(f"    Experiment {e}: values {n.to_dict()}; subjects with both languages", {f"{a} {b}": int(v) for (a, b), v in p.items()})


def verdict(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def by_selection(function, *arguments):
    """Outcome of a claim's criterion under every selection of the LIs; the first is the main one."""
    print("\\nOutcome by selection:", {how: function(how, *arguments, show=how == "marked") for how in lat.SELECTIONS})
''')
md('''
## Behavior and proficiency
''')
claim('exp1-ln-proficiency','''
for name, who in {"final sample": final["I"], "all scanned": list(people["I"].index)}.items():
    q = people["I"].loc[who]
    b, a = q[q.group == "basic"].Ln.dropna(), q[q.group == "advanced"].Ln.dropna()
    t = stats.ttest_ind(b, a, equal_var=False)
    ok = abs(b.mean() - 52.6) <= 5.26 and abs(a.mean() - 87.96) <= 8.8
    print(f"{name}: basic {b.mean():.2f} (SD {b.std():.2f}, n {len(b)} of {(q.group == 'basic').sum()}), advanced {a.mean():.2f} "
          f"(SD {a.std():.2f}, n {len(a)} of {(q.group == 'advanced').sum()}); t({t.df:.1f}) = {t.statistic:.2f}, p = {t.pvalue:.2g}; "
          f"d = {(a.mean() - b.mean()) / lat.pooled_sd(a, b):.2f}; "
          + verdict(ok and t.pvalue < 0.05 and a.mean() > b.mean(), t.pvalue < 0.05 and a.mean() > b.mean()))
''')
claim('exp1-groups-matched','''
for name, who in {"final sample": final["I"], "all scanned": list(people["I"].index)}.items():
    q = people["I"].loc[who]
    ps = []
    for c in ("age", "L1"):
        b, a = q[q.group == "basic"][c].dropna(), q[q.group == "advanced"][c].dropna()
        t = stats.ttest_ind(b, a, equal_var=False)
        ps.append(t.pvalue)
        print(f"{name}, {c}: basic {b.mean():.2f} (SD {b.std():.2f}, n {len(b)}), advanced {a.mean():.2f} (SD {a.std():.2f}, n {len(a)}); "
              f"t({t.df:.1f}) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
    counts = pd.crosstab(q.group, q.sex)
    chi = stats.chi2_contingency(counts)
    ps.append(chi[1])
    print(f"{name}, sex: {counts.to_dict('index')}; chi2(1) = {chi[0]:.2f}, p = {chi[1]:.2f} (continuity correction; without it p = "
          f"{stats.chi2_contingency(counts, correction=False)[1]:.2f}); " + ("reproduced" if min(ps) >= 0.05 else "not_reproduced"))
print("Columns of participants.tsv:", list(people["I"].columns), "(no IQ)")
''')
claim('exp2-ln-proficiency','''
def proficiency(who, name):
    q = people["II"].loc[who]
    ln, l1 = (stats.ttest_rel(q[f"{c}_ses-02"], q[f"{c}_ses-01"]) for c in ("Ln", "L1"))
    b, a = q["Ln_ses-01"], q["Ln_ses-02"]
    ok = abs(b.mean() - 58.0) <= 5.8 and abs(a.mean() - 62.89) <= 6.29
    up = ln.pvalue < 0.05 and ln.statistic > 0
    print(f"{name} (n {len(q)}): Ln {b.mean():.2f} (SD {b.std():.2f}) to {a.mean():.2f} (SD {a.std():.2f}), t({ln.df}) = {ln.statistic:.2f}, "
          f"p = {ln.pvalue:.2g}; L1 {q['L1_ses-01'].mean():.2f} to {q['L1_ses-02'].mean():.2f}, t = {l1.statistic:.2f}, p = {l1.pvalue:.2f}; "
          + verdict(ok and up and l1.pvalue >= 0.05, up))

everyone = list(people["II"].index)
proficiency(final["II"], "(a) final sample")
proficiency(everyone, "(b) all scanned")
print("\\nVariant, without sub-17 to sub-24, whose Ln score after training is 46 for every one:")
proficiency([s for s in final["II"] if s < "sub-17"], "final sample, sub-01 to sub-16")
proficiency([s for s in everyone if s < "sub-17"], "all scanned, sub-01 to sub-16")
''')
code('''
# Accuracy per subject, session, language (task) and modality (trial_type 1 printed, 2 spoken).
# `correct` is 0 for a wrong response and for no response alike (events.json), so trials without a
# response count as errors; the other reading of block BEHAVIOR, point 3, cannot be run.
def accuracy(e, blank_runs):
    t = events[e][events[e].trial_type.isin([1, 2])].copy()
    if not blank_runs:   # leave out a modality's trials of a run in which no response is correct
        t = t[t.groupby(["file", "trial_type"]).correct.transform("sum") > 0]
    t["language"], t["modality"] = t.task.str[-2:], t.trial_type.map({1: "Reading", 2: "Speech"})
    index = ["subject", "session"] if e == "II" else ["subject"]
    cells = t.groupby(index + ["language", "modality"]).correct.mean().mul(100)
    return cells.unstack([c for c in ("session", "language", "modality") if c != "subject" and c in cells.index.names]).dropna().astype(float)


for e in files:
    for blank in (True, False):
        table = accuracy(e, blank)
        print(f"Experiment {e}, blank runs {'kept' if blank else 'left out'}: {len(table)} subjects with complete data; "
              f"percent correct, mean per cell:", {"/".join(k): round(v, 1) for k, v in table.mean().items()})
low = accuracy("I", True).mean(axis=1).sort_values().head(3)
print("Lowest mean accuracy in Experiment I (guessing gives 50):", low.round(1).to_dict())
''')
claim('exp1-accuracy-interaction','''
samples = {"final sample": final["I"], "final sample with comprehension LIs": [s for s in final["I"] if s != "sub-07"],
           "final sample without sub-26": [s for s in final["I"] if s != "sub-26"], "all with events": list(people["I"].index)}
for blank in (True, False):
    for name, who in samples.items():
        q = accuracy("I", blank)
        q = q[q.index.isin(who)]
        language = q.T.groupby(level="language").mean().T
        basic = (people["I"].group.loc[q.index] == "basic").to_numpy()
        # With two levels per factor the Group x Language F is the squared t of the Ln - L1 differences.
        d = language.Ln - language.L1
        i = stats.ttest_ind(d[~basic], d[basic])
        ln = stats.ttest_ind(language.Ln[~basic], language.Ln[basic], equal_var=False, alternative="greater")
        l1 = stats.ttest_ind(language.L1[~basic], language.L1[basic], equal_var=False)
        post = ln.pvalue < 0.05 and l1.pvalue >= 0.05
        print(f"{name}, blank runs {'kept' if blank else 'out'} (n {basic.sum()} + {(~basic).sum()}): F(1,{len(q) - 2}) = {i.statistic ** 2:.2f}, "
              f"p = {i.pvalue:.2g}; Ln {language.Ln[basic].mean():.1f} v {language.Ln[~basic].mean():.1f}, t({ln.df:.1f}) = {ln.statistic:.2f}, "
              f"p1 = {ln.pvalue:.2g}; L1 {language.L1[basic].mean():.1f} v {language.L1[~basic].mean():.1f}, t({l1.df:.1f}) = {l1.statistic:.2f}, "
              f"p = {l1.pvalue:.2g}; " + verdict(i.pvalue < 0.05 and post, i.pvalue < 0.05 or post))
print("(basic v advanced, percent correct; the first row is the main one)")
''')
claim('exp2-accuracy-language-modality','''
samples = {"final sample": final["II"], "final sample without sub-13": [s for s in final["II"] if s != "sub-13"], "all with events": list(people["II"].index)}
for blank in (True, False):
    for name, who in samples.items():
        q = accuracy("II", blank)
        q = q[q.index.isin(who)]
        language, modality = (q.T.groupby(level=k).mean().T for k in ("language", "modality"))
        # Main effects of two-level within-subject factors: squared paired t of the marginal means.
        a, b = stats.ttest_rel(language.L1, language.Ln), stats.ttest_rel(modality.Reading, modality.Speech)
        yes = [a.pvalue < 0.05 and a.statistic > 0, b.pvalue < 0.05 and b.statistic > 0]
        print(f"{name}, blank runs {'kept' if blank else 'out'} (n {len(q)}): L1 {language.L1.mean():.1f} v Ln {language.Ln.mean():.1f}, "
              f"F(1,{len(q) - 1}) = {a.statistic ** 2:.1f}, p = {a.pvalue:.2g}; reading {modality.Reading.mean():.1f} v speech {modality.Speech.mean():.1f}, "
              f"F = {b.statistic ** 2:.1f}, p = {b.pvalue:.2g}; " + verdict(all(yes), any(yes)))
        if name == "final sample" and blank:
            print("   subjects with L1 above Ln:", int((language.L1 > language.Ln).sum()), "; with reading above speech:", int((modality.Reading > modality.Speech).sum()))
''')
md('''
## Lateralization by modality (Figure 2)
''')
INT='''
def modality_claim(how, e, show):
    rows = pd.DataFrame([lat.modality_tests(chosen[how][e], *p) for p in
                         (("Reading", "Production"), ("Speech", "Production"), ("Reading", "Speech"))])
    left = (rows.median_2 > rows.median_1)[:2].all()
    if show:
        print(rows.to_string(index=False))
        print("One-sided p of the rank-sum tests (smaller tail):", [float(f"{p / 2:.2g}") for p in rows.p_ranksum])
        for level in lat.LEVELS[e]:
            q = chosen[how][e][chosen[how][e].level == level]
            print("  medians,", level, q.groupby("modality").li.median().round(3).to_dict())
    grades = []
    for p in (rows.p_signed, rows.p_ranksum):
        grades.append(2 if left and (p < 0.05).all() else 1 if left and (p[:2] < 0.05).all() else 0)
    if show:
        print("Reading (a) signed rank and (b) rank sum give:", [verdict(g == 2, g == 1) for g in grades])
    return verdict(max(grades) == 2, max(grades) == 1)
'''
claim('fig2a-modality-differences',INT+'''

print("Printed: reading v production W = 421, speech v production W = 824, reading v speech W = 1998.5, p = 0.021")
by_selection(modality_claim, "I")
for how in lat.SELECTIONS:
    r = lat.modality_tests(chosen[how]["I"], "Reading", "Speech")
    s = [lat.modality_tests(chosen[how]["I"], m, "Production")["W"] for m in ("Reading", "Speech")]
    print(f"{how:12s} reading v speech: signed rank p = {r['p_signed']:.3f}, rank sum W = {r['W']}, p = {r['p_ranksum']:.3f}; "
          f"W of reading, speech v production = {s}")
''')
claim('fig2b-modality-differences','''
print("Printed: reading v production W = 1099, speech v production W = 729.5, reading v speech W = 3840, p = 0.012")
by_selection(modality_claim, "II")
''')
claim('fig2a-comprehension-variable-production-left','''
def spread_claim(how, e, show):
    table = chosen[how][e]
    s = table.groupby(["modality", "language"]).li.agg(["mean", "std", "min", "max"])
    limits = table.groupby("modality").li.agg(["min", "max"])
    wide_range = {m: limits["min"][m] <= -0.8 and limits["max"][m] >= 0.8 for m in ("Reading", "Speech")}
    comprehension, production = s.loc[["Reading", "Speech"]], s.loc["Production"]
    bilateral = {"a": ((comprehension["mean"] - comprehension["std"] <= 0) & (comprehension["mean"] + comprehension["std"] >= 0)).all(),
                 "b": (comprehension["mean"].abs() <= 0.2).all()}
    left = {"a": (production["mean"] - production["std"] > 0).all(), "b": (production["mean"] > 0.2).all()}
    tighter = all(production["std"][l] < s["std"][m, l] for m in ("Reading", "Speech") for l in ("L1", "Ln"))
    if show:
        print(s.to_string())
        print("(1) range over both languages:", {m: (limits["min"][m], limits["max"][m], bool(wide_range[m])) for m in wide_range})
        print("(2) reading and speech bilateral:", {k: bool(v) for k, v in bilateral.items()}, "; production left:", {k: bool(v) for k, v in left.items()},
              "; production SD below that of reading and speech in both languages:", tighter)
    full = all(wide_range.values()) and any(bilateral[k] and left[k] for k in "ab")
    return verdict(full, any(left.values()) and tighter)


by_selection(spread_claim, "I")
''')
claim('fig2b-comprehension-variable-production-left','''
by_selection(spread_claim, "II")
''')
code('''
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
for ax, e in zip(axes, files):
    q = chosen["marked"][e]
    for i, m in enumerate(lat.MODALITIES):
        for j, l in enumerate(("L1", "Ln")):
            v = q[(q.modality == m) & (q.language == l)].li.dropna().to_numpy()
            x = i + (j - 0.5) * 0.4
            ax.plot(x + np.linspace(-0.12, 0.12, len(v)), v, ".", color=("#3b6ea5", "#c46a2b")[j], ms=5, label=l if i == 0 else None)
            ax.errorbar(x, v.mean(), v.std(ddof=1), color="black", marker="_", capsize=3)
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set(title=f"Experiment {e}", xticks=range(3), xticklabels=lat.MODALITIES, ylim=(-1.05, 1.05))
axes[0].set_ylabel("Laterality index (+1 left)")
axes[0].legend(frameon=False)
plt.show()
print("Every value lies inside the axes. Bars are mean and SD.")
''')
claim('l1-laterality-differs-between-experiments','''
def experiments_claim(how, show):
    grades = []
    for reading, levels in {"(a) before": ["Before"], "(b) both times": ["Before", "After"]}.items():
        one, two = chosen[how]["I"], chosen[how]["II"]
        two = two[two.level.isin(levels)]
        for name, m in {"reading": ["Reading"], "speech": ["Speech"], "pooled": ["Reading", "Speech"]}.items():
            gap = {(l, k): getattr(one[one.modality.isin(m) & (one.language == l)].li, k)() - getattr(two[two.modality.isin(m) & (two.language == l)].li, k)()
                   for l in ("L1", "Ln") for k in ("mean", "median")}
            if show:
                print(reading, name, "Experiment I minus II:", {" ".join(k): round(v, 3) for k, v in gap.items()})
        larger = [abs(gap["L1", k]) > abs(gap["Ln", k]) for k in ("mean", "median")]
        more_left = all(gap["L1", k] > 0 for k in ("mean", "median"))
        grades.append(2 if all(larger) and more_left else 1 if any(larger) else 0)
    return verdict(max(grades) == 2, max(grades) == 1)


by_selection(experiments_claim)
''')
md('''
## Association of L1 and Ln laterality (Figure 3)
''')
claim('fig3a-l1-ln-correlation-reverses','''
def correlations(how, e):
    out = {}
    for m in lat.MODALITIES:
        for level in lat.LEVELS[e]:
            q = points[how][e][(points[how][e].modality == m) & (points[how][e].level == level)]
            r = stats.pearsonr(q.L1, q.Ln)
            low, high = r.confidence_interval()
            out[m, level] = dict(n=len(q), r=r.statistic, p=r.pvalue, ci_low=low, ci_high=high)
    return pd.DataFrame(out).T


def reversal_claim(how, e, show):
    table = correlations(how, e)
    if show:
        print(table.to_string())
    low, high = ({m: table.r[m, level] for m in lat.MODALITIES} for level in lat.LEVELS[e])
    full = all(v > 0 for v in low.values()) and high["Reading"] < 0 and high["Speech"] < 0 and high["Production"] >= 0
    turned = {m: low[m] > 0 and high[m] < 0 for m in lat.MODALITIES}
    return verdict(full, (turned["Reading"] or turned["Speech"]) and not turned["Production"])


by_selection(reversal_claim, "I")
''')
claim('fig3b-l1-ln-correlation-reverses','''
by_selection(reversal_claim, "II")
print("r of production after training by selection:", {how: round(correlations(how, "II").r["Production", "After"], 3) for how in lat.SELECTIONS})
''')
claim('fig3a-q-reading-speech-production','''
def q_claim(how, e, show):
    r = correlations(how, e).r
    q = {m: lat.cohen_q(r[m, lat.LEVELS[e][0]], r[m, lat.LEVELS[e][1]]) for m in lat.MODALITIES}
    order = abs(q["Reading"]) > abs(q["Speech"]) > abs(q["Production"])
    sizes = {k: [lat.size(v, k) for v in q.values()] for k in "ab"}
    if show:
        print("Cohen's q (first level minus second):", {m: round(v, 3) for m, v in q.items()}, "; ordered:", order)
        print("Sizes, (a) benchmark as lower bound", sizes["a"], "; (b) nearest benchmark", sizes["b"])
    return verdict(order and ["large", "medium", "small"] in sizes.values(), order)


by_selection(q_claim, "I")
''')
claim('fig3b-q-reading-speech-production','''
by_selection(q_claim, "II")
''')
md('''
## Dissociation of L1 and Ln (Figure 4)
''')
claim('fig4a-ldi-increase','''
def ldi_tests(how, e, value):
    out = {}
    for name in ("All",) + lat.MODALITIES:
        q = points[how][e]
        q = q if name == "All" else q[q.modality == name]
        first, second = lat.LEVELS[e]
        if e == "I":
            x, y = q[q.level == first][value], q[q.level == second][value]
            w, p = lat.mann_whitney(x, y)
            up, n = w < len(x) * len(y) / 2, f"{len(x)}/{len(y)}"
            less = stats.mannwhitneyu(x, y, alternative="less").pvalue
        else:
            pair = q.pivot(index=["subject", "modality"], columns="level", values=value).dropna()
            x, y = pair[first], pair[second]
            w, p = lat.signed_rank(x, y)
            up, n = w < len(pair) * (len(pair) + 1) / 4, len(pair)
            less = stats.wilcoxon(x, y, alternative="less").pvalue
        out[name] = {"W or V": w, "p": p, "p one-sided (rise)": less, "n": n, "median 1": x.median(), "median 2": y.median(), "higher second": bool(up)}
    return pd.DataFrame(out).T


def ldi_claim(how, e, show):
    grades = []
    for value, name in {"ldi": "(a) signed index", "absolute": "(b) absolute value"}.items():
        t = ldi_tests(how, e, value)
        up = {m: t.p[m] < 0.05 and t["higher second"][m] for m in t.index}
        quiet = t.p["Speech"] >= 0.05 and (up["Production"] if e == "I" else t.p["Production"] >= 0.05)
        grades.append(2 if up["All"] and up["Reading"] and quiet else 1 if up["All"] and up["Reading"] else 0)
        if show:
            print(name)
            print(t.to_string())
    return verdict(max(grades) == 2, max(grades) == 1)


print("Printed: across W = 584.5, p = 0.013; reading 41, 0.007; speech 88, 0.579; production 53.5, 0.022")
by_selection(ldi_claim, "I")
print("\\n(b) with sub-25's unmarked value also out (marked+rule):")
print(ldi_tests("marked+rule", "I", "absolute").to_string())
mean = points["marked"]["I"].groupby(["subject", "level"])[["ldi", "absolute"]].mean().reset_index()
print("\\nVariant, modalities averaged within subject:", {v: round(lat.mann_whitney(mean[mean.level == "Basic"][v], mean[mean.level == "Advanced"][v])[1], 4) for v in ("ldi", "absolute")})
''')
claim('fig4b-ldi-increase','''
print("Printed: across V = 374.5, p = 0.023; reading 15, 0.004; speech 53, 0.142; production 78, 0.330")
by_selection(ldi_claim, "II")
''')
claim('fig4a-d-reading-speech-production','''
def d_claim(how, e, show):
    rows = {}
    for m in lat.MODALITIES:
        q = points[how][e][points[how][e].modality == m]
        first, second = lat.LEVELS[e]
        if e == "I":
            x, y = q[q.level == first].ldi, q[q.level == second].ldi
            rows[m] = {"(a) medians / pooled SD": (y.median() - x.median()) / lat.pooled_sd(x, y),
                       "(b) means / pooled SD": (y.mean() - x.mean()) / lat.pooled_sd(x, y)}
        else:
            pair = q.pivot(index="subject", columns="level", values="ldi").dropna()
            d = pair[second] - pair[first]
            rows[m] = {"(a) SD of changes": d.mean() / d.std(), "(b) pooled SD": d.mean() / lat.pooled_sd(pair[first], pair[second]),
                       "(c) SD before": d.mean() / pair[first].std()}
    table, grades = pd.DataFrame(rows), []
    for name, r in table.iterrows():
        order = abs(r.Reading) > abs(r.Speech) > abs(r.Production)
        sizes = {k: [lat.size_d(v, k) for v in r] for k in "ab"}
        grades.append(2 if order and ["large", "medium", "small"] in sizes.values() else 1 if order else 0)
        if show:
            print(name, r.round(3).to_dict(), "ordered by absolute size:", bool(order), "; sizes", sizes)
    return verdict(max(grades) == 2, max(grades) == 1)


by_selection(d_claim, "I")
print("Beside them, the tests of the same index (two-sided p):", ldi_tests("marked", "I", "ldi").p.astype(float).round(4).to_dict())
''')
claim('fig4b-d-reading-speech-production','''
by_selection(d_claim, "II")
''')
claim('exp2-hemisphere-switches','''
def paired_index(how):
    q = points[how]["II"].pivot(index=["subject", "modality"], columns="level", values=["ldi", "absolute"]).dropna()
    return q


def switches_claim(how, show):
    q = paired_index(how)
    turned = (q["ldi", "Before"] < 0) & (q["ldi", "After"] > 0)
    count = turned.groupby(level="modality").sum()
    if show:
        back = (q["ldi", "Before"] > 0) & (q["ldi", "After"] < 0)
        print(pd.DataFrame({"pairs": q.groupby(level="modality").size(), "same before": (q["ldi", "Before"] < 0).groupby(level="modality").sum(),
                            "same to opposite": count, "opposite to same": back.groupby(level="modality").sum()}).loc[list(lat.MODALITIES)].to_string())
        for m in lat.MODALITIES:
            print("  same to opposite,", m, [i[0] for i in turned[turned].index if i[1] == m])
    r, s, p = (count[m] for m in lat.MODALITIES)
    return verdict(r > s > 0 and p == 0, r > s > p and p > 0 or (r > s and s == 0 and p == 0))


by_selection(switches_claim)
''')
claim('exp2-dissociation-maintained','''
def maintained_claim(how, show):
    q = paired_index(how)
    opposite, same = q[q["ldi", "Before"] > 0], q[q["ldi", "Before"] < 0]
    kept = opposite["ldi", "After"] > 0
    change = {"(a) |L1 - Ln|": same["absolute", "After"] - same["absolute", "Before"], "(b) signed index": same["ldi", "After"] - same["ldi", "Before"]}
    if show:
        print("Opposite before:", len(kept), "pairs, still opposite after:", int(kept.sum()), "; by modality",
              {m: f"{int(v.sum())} of {len(v)}" for m, v in kept.groupby(level="modality")})
        for name, c in change.items():
            print("Same before, median change of", name, round(c.median(), 3), "over", len(c), "pairs; by modality",
                  c.groupby(level="modality").median().round(3).to_dict())
    rises = any(c.median() > 0 for c in change.values())
    return verdict(kept.all() and rises, kept.mean() > 0.5 and rises)


by_selection(maintained_claim)
''')
md('''
## Joint L1 and Ln distributions (Figure 5)
''')
claim('fig5ia-comprehension-production-differ','''
def joint_tests(how, e, comparison):
    rows = {}
    for level in lat.LEVELS[e]:
        a, b = lat.clouds(points[how][e], level, comparison)
        x, y = a[["L1", "Ln"]].to_numpy(), b[["L1", "Ln"]].to_numpy()
        gap = float(np.linalg.norm(x.mean(0) - y.mean(0)))
        for name, (f, f1, f2, p) in {"(a) MANOVA": lat.manova(x, y), "(b) ANOVA-type": lat.ats(x, y, False),
                                     "(b) ANOVA-type, ranks": lat.ats(x, y, True)}.items():
            rows[level, name] = {"n": f"{len(x)}/{len(y)}", "F": round(f, 3), "df1": round(f1, 1), "df2": round(f2, 1), "p": p, "centroid distance": gap}
    return pd.DataFrame(rows).T


def differ_claim(how, e, show):
    t = joint_tests(how, e, "comprehension-production")
    if show:
        print(t.to_string())
    counts = [sum(t.p[level, name] < 0.05 for level in lat.LEVELS[e]) for name in t.index.get_level_values(1).unique()]
    return verdict(max(counts) == 2, max(counts) == 1)


print("Printed: basic F(1.8,65.2) = 11.73, p = 0.0005; advanced F(1.9,63.8) = 22.96, p = 0.00000002")
by_selection(differ_claim, "I")
print("\\nWith sub-25's unmarked value also out (marked+rule):")
print(joint_tests("marked+rule", "I", "comprehension-production").to_string())
''')
claim('fig5ib-comprehension-production-differ','''
print("Printed: before F(1.7,73.2) = 21.67, p = 0.0000002; after F(1.7,70.7) = 38.94, p = 0.0000000000004")
by_selection(differ_claim, "II")
''')
claim('fig5ia-comprehension-production-dissociate','''
def separation(how, e, comparison):
    """Tests on distances, and the joint distribution difference, for the two levels."""
    first, second = lat.LEVELS[e]
    sets = {level: lat.clouds(points[how][e], level, comparison) for level in (first, second)}
    d = {level: lat.distances(*sets[level]) for level in sets}
    tests = {}
    for name, keep in {"(a) all pairs": lambda t: t, "(b) not within a subject": lambda t: t[~t.same], "variant: within a subject": lambda t: t[t.same]}.items():
        x, y = keep(d[first]), keep(d[second])
        if e == "I":
            w, p = lat.mann_whitney(x.distance, y.distance)
            rise, n = w < len(x) * len(y) / 2, f"{len(x)}/{len(y)}"
        else:
            pair = x.merge(y, on=["one", "other"])
            w, p = lat.signed_rank(pair.distance_x, pair.distance_y)
            rise, n = w < len(pair) * (len(pair) + 1) / 4, len(pair)
            x, y = pair.rename(columns={"distance_x": "distance"}), pair.rename(columns={"distance_y": "distance"})
        tests[name] = {"W or V": w, "p": p, "n": n, "median 1": x.distance.median(), "median 2": y.distance.median(), "larger second": bool(rise)}
    index = {}
    for name, robust in {"(a) covariance": False, "(b) robust t": True}.items():
        values = [lat.jdd(*(s[["L1", "Ln"]].to_numpy() for s in sets[level]), robust) for level in (first, second)]
        index[name] = {f"{k} {i + 1}": values[i][j] for j, k in enumerate(("index", "distance", "angle")) for i in (0, 1)}
    return pd.DataFrame(tests).T, pd.DataFrame(index).T


def dissociate_claim(how, e, target, tolerance, show):
    tests, index = separation(how, e, "comprehension-production")
    index["change %"] = 100 * (index["index 2"] - index["index 1"]) / index["index 1"]
    if show:
        print(index.to_string())
        print(tests.to_string())
    holds = any(tests.p[n] < 0.05 and tests["larger second"][n] for n in tests.index[:2])
    near = (abs(index["change %"] - target) <= tolerance).any()
    return verdict(near and holds, (index["change %"] > 0).any() and holds)


by_selection(dissociate_claim, "I", 1042.35, 104.2)
for how in lat.SELECTIONS:
    t = separation(how, "I", "comprehension-production")[1]
    print(f"{how:12s} change of the index:", {k: round(100 * (r["index 2"] / r["index 1"] - 1), 1) for k, r in t.iterrows()},
          "; angle in the basic group:", {k: round(r["angle 1"], 1) for k, r in t.iterrows()})
''')
claim('fig5ib-comprehension-production-dissociate','''
by_selection(dissociate_claim, "II", 47.38, 4.74)
''')
claim('fig5iia-reading-speech-same','''
def same_claim(how, e, show):
    t = joint_tests(how, e, "reading-speech")
    if show:
        print(t.to_string())
    return "reproduced" if all(t.p[level, "(a) MANOVA"] >= 0.05 for level in lat.LEVELS[e]) else "not_reproduced"


print("Printed: basic F(1.9,45.5) = 1.84, p = 0.18; advanced F(1.7,41.4) = 0.32, p = 0.71")
by_selection(same_claim, "I")
''')
claim('fig5iib-reading-speech-same','''
print("Printed: before F(1.9,71.2) = 1.98, p = 0.15; after F(1.8,60.5) = 2.09, p = 0.13")
by_selection(same_claim, "II")
''')
claim('fig5iia-reading-speech-converge','''
def converge_claim(how, e, target, tolerance, show):
    tests, index = separation(how, e, "reading-speech")
    index["(a) fall %"] = 100 * (index["index 1"] - index["index 2"]) / index["index 1"]
    index["(b) rise of 1 - index %"] = 100 * (index["index 1"] - index["index 2"]) / (1 - index["index 1"])
    if show:
        print(index.to_string())
        print(tests.to_string())
    near = (abs(index[["(a) fall %", "(b) rise of 1 - index %"]] - target) <= tolerance).to_numpy().any()
    falls = (index["(a) fall %"] > 0).any()
    if e == "I":
        return verdict(near and any(tests.p[n] >= 0.05 for n in tests.index[:2]), falls)
    holds = any(tests.p[n] < 0.05 and not tests["larger second"][n] for n in tests.index[:2])
    return verdict(near and holds, falls and holds)


by_selection(converge_claim, "I", 87.27, 8.73)
''')
claim('fig5iib-reading-speech-converge','''
by_selection(converge_claim, "II", 27.13, 2.71)
''')
code('''
fig, axes = plt.subplots(1, 4, figsize=(13, 3.5), sharex=True, sharey=True)
colors = dict(zip(lat.MODALITIES, ("#3b6ea5", "#5a9e6f", "#c46a2b")))
turn = np.linspace(0, 2 * np.pi, 200)
for ax, (e, level) in zip(axes, [(e, l) for e in files for l in lat.LEVELS[e]]):
    for m in lat.MODALITIES:
        q = points["marked"][e]
        q = q[(q.level == level) & (q.modality == m)][["L1", "Ln"]].to_numpy()
        value, vector = np.linalg.eigh(np.cov(q.T))
        ring = q.mean(0)[:, None] + vector @ (np.sqrt(value * stats.chi2.ppf(0.85, 2))[:, None] * np.array([np.cos(turn), np.sin(turn)]))
        ax.plot(*q.T, ".", color=colors[m])
        ax.plot(*ring, color=colors[m], lw=1, label=m)
    ax.set(title=f"{e}, {level.lower()}", xlabel="LI, L1", xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), aspect="equal")
axes[0].set_ylabel("LI, Ln")
axes[0].legend(frameon=False, fontsize=7)
plt.tight_layout()
plt.show()
print("85% ellipses from the sample covariance; every point lies inside the axes.")
''')
md(R['_summary']) if '_summary' in R else None
PY
. $TMPDIR/v/bin/activate; uv pip install -q ipykernel nbconvert; python $TMPDIR/build.py && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 --output-dir $TMPDIR/o reproduce_gurunandan_2020.ipynb 2>&1 | tail -15
cat > $TMPDIR/show.py <<'E'
import json,sys
for c in json.load(open(sys.argv[1]))['cells']:
    if c['cell_type']=='code':
        print('#####',c['metadata'].get('tags'))
        for o in c['outputs']: print(''.join(o.get('text',[])) if 'text' in o else '[img]')
E
python $TMPDIR/show.py $TMPDIR/o/reproduce_gurunandan_2020.ipynb > $TMPDIR/out.txt; wc $TMPDIR/out.txt; head -c 28000 $TMPDIR/out.txt
```

```
[NbConvertApp] Making directory /tmp/claude-1001/o
[NbConvertApp] Converting notebook reproduce_gurunandan_2020.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 278735 bytes to /tmp/claude-1001/o/reproduce_gurunandan_2020.ipynb

real	0m21.358s
user	0m7.842s
sys	0m0.726s
  527  5130 40020 /tmp/claude-1001/out.txt
##### None
Experiment I, ds003542 version 1.0.0: 1344 files, 34 participants, 180 LI rows, 179 comprehension events files
Experiment II, ds003545 version 1.0.0: 1574 files, 24 participants, 244 LI rows, 184 comprehension events files

##### ['sanity']

Experiment I. LI values per cell (n, mean, SD, min, max; scale +1 left to -1 right)
                              count    mean    std   min  max
modality   language level                                    
Production L1       Advanced     15  0.4547 0.3933 -0.46 0.86
                    Basic        17  0.4674 0.3096  -0.2 0.86
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:fig4b-ldi-increase/,$p' $TMPDIR/out.txt; cd $TMPDIR; . v/bin/activate; PYTHONPATH=entries/gurunandan-2020 python - <<'E'
import laterality as lat
for e,d in lat.EXPERIMENTS.items():
    f=lat.list_files(d); t=lat.read_li(f,e)
    print(e,{h:lat.select(t,h,list(t[t.modality=='Reading' if e=='I' else t.modality=='Production'].subject)).groupby('modality').li.std().round(4).to_dict() for h in lat.SELECTIONS})
    if e=='I': print(len(lat.read_bytes(f,'sub-16/func/sub-16_task-compL1_run-3_events.tsv')),lat.read_bytes(f,'sub-16/func/sub-16_task-compL1_run-3_events.tsv')[:200])
E
```

```
##### ['claim:fig4b-ldi-increase']
Printed: across V = 374.5, p = 0.023; reading 15, 0.004; speech 53, 0.142; production 78, 0.330
(a) signed index
           W or V       p p one-sided (rise)   n median 1 median 2 higher second
All           393 0.07096            0.03548  47    -0.07    0.301          True
Reading        18 0.01508           0.007538  15    -0.02     0.57          True
Speech         67  0.6777             0.3389  17   -0.034    0.238          True
Production     54  0.7615             0.3808  15    -0.23    -0.18          True
(b) absolute value
           W or V        p p one-sided (rise)   n median 1 median 2 higher second
All         374.5  0.04493            0.02246  47     0.33     0.45          True
Reading        15 0.008362           0.004181  15     0.25     0.57          True
Speech         53   0.2842             0.1421  17     0.43    0.457          True
Production     78   0.3303             0.8486  15     0.31     0.24         False


Outcome by selection: {'marked': 'reproduced', 'marked+rule': 'reproduced', 'rule': 'reproduced', 'all': 'reproduced', 'final': 'not_reproduced'}

##### ['claim:fig4a-d-reading-speech-production']
(a) medians / pooled SD {'Reading': 1.391, 'Speech': 1.14, 'Production': -0.569} ordered by absolute size: True ; sizes {'a': ['large', 'large', 'medium'], 'b': ['large', 'large', 'medium']}
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gurunandan-2020 && python3 - <<'PY'
import os
p=os.environ['TMPDIR']+'/cells.py'; t=open(p).read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r('import re\nimport warnings','import hashlib\nimport json\nimport re\nimport struct\nimport warnings')
r('import json\nlevels','levels'); r('import struct\nheader','header')
r('pd.set_option("display.width"','np.set_printoptions(legacy="1.25")   # plain numbers in printed dictionaries\npd.set_option("display.width"')
r('''          f"{events[e].file.nunique()} comprehension events files")
''','''          f"{events[e].file.nunique()} comprehension events files with rows")
    for name in ["participants.tsv", "participants.json", f"derivatives/JNeuro_LI_data_experiment{ {'I': 1, 'II': 2}[e] }.xlsx",
                 "derivatives/mask/language.hdr", "derivatives/mask/language.img"]:
        print("   ", name, files[e].id[name])
    read = files[e][files[e].index.str.contains("task-comp") & files[e].index.str.endswith("_events.tsv")].sort_index()
    print(f"    {len(read)} task-comp events.tsv files, SHA-1 of their sorted ids joined by newlines:",
          hashlib.sha1("\\\\n".join(read.id).encode()).hexdigest())
''')
r('''print("Longest run of one value in Ln_ses-01:", 2 if (table["Ln_ses-01"].diff() == 0).any() else 1)
''','''for c in ("Ln_ses-01", "Ln_ses-02"):
    print("Longest run of one value in", c, "is", int(table.groupby((table[c].diff() != 0).cumsum()).size().max()), "subjects")
''')
r('''print("Experiment I, sub-16 compL1 run-3 events present:", "sub-16/func/sub-16_task-compL1_run-3_events.tsv" in files["I"].index)
''','''print("Experiment I, content of sub-16 compL1 run-3 events:", lat.read_bytes(files["I"], "sub-16/func/sub-16_task-compL1_run-3_events.tsv"))
''')
r('''              "; production SD below that of reading and speech in both languages:", tighter)
    full''','''              "; production SD below that of reading and speech in each language:", tighter)
        print("SD with both languages together:", table.groupby("modality").li.std().round(4).to_dict())
    full''')
r('''by_selection(spread_claim, "I")
''','''by_selection(spread_claim, "I")
print("SD with both languages together, by selection:")
for how in lat.SELECTIONS:
    print(f"    {how:12s}", chosen[how]["I"].groupby("modality").li.std().round(4).to_dict())
''')
open(p,'w').write(t)

import json
R={}
R['_header']='''# Reproducing Gurunandan et al. (2020) from OPENNEURO:ds003542 and OPENNEURO:ds003545

**Paper.** Gurunandan K, Arnaez-Telleria J, Carreiras M, Paz-Alonso PM (2020). Converging Evidence for
Differential Specialization and Plasticity of Language Systems. *Journal of Neuroscience*.
[doi:10.1523/jneurosci.0851-20.2020](https://doi.org/10.1523/jneurosci.0851-20.2020). The claims file was
written from the text served by PubMed Central (PMC7726546), without the figures.

**Datasets.** Experiment I is OPENNEURO:ds003542, snapshot 1.0.0 (doi 10.18112/openneuro.ds003542.v1.0.0),
34 adults learning Basque. Experiment II is OPENNEURO:ds003545, snapshot 1.0.0 (doi
10.18112/openneuro.ds003545.v1.0.0), 24 adolescents learning English, scanned before and after training.
The paper cites no version. 1.0.0 is the version this attempt was given for both; for ds003542 the archive
lists no other. The ids of the files read are printed by the first cell.

**What is analysed.** The laterality indices (LIs) that the authors deposited in `derivatives/` as the data
of the paper's results, `participants.tsv`, and the comprehension events files. The LIs are not recomputed
from the images.

No random numbers are drawn in this notebook.

| Claims | Status |
|---|---|
| Proficiency and matching: exp1-ln-proficiency, exp1-groups-matched, exp2-ln-proficiency | tested |
| Accuracy: exp1-accuracy-interaction, exp2-accuracy-language-modality | tested |
| exp1-rt-language, exp2-rt-training | blocked: no response times in the dataset |
| exp1-fluency-interaction, exp2-fluency-language | blocked: no fluency scores in the dataset |
| Figure 2: fig2a and fig2b (two claims each), l1-laterality-differs-between-experiments | tested |
| Figure 3: fig3a and fig3b (two claims each) | tested |
| Figure 4: fig4a and fig4b (two claims each), exp2-hemisphere-switches, exp2-dissociation-maintained | tested |
| Figure 5: fig5ia, fig5ib, fig5iia, fig5iib (two claims each) | tested |
'''
R['_check']='''Every LI lies between -1 and +1, none is exactly 0, and the group labels of the LI workbook and
`participants.tsv` agree. The mask is bilateral, with 14152 and 14942 voxels on the two sides.

The files do not label the paper's final samples (29 and 19). The 29 subjects of Experiment I with
comprehension LI rows are 14 basic and 15 advanced, as in the paper. The 19 of Experiment II with
production LI rows are 16 F and 3 M and give the Ln score before training and both L1 scores of Table 1
exactly. These are taken as the final samples. The LI workbooks hold more: 32 subjects for production in
Experiment I and 21 for comprehension in Experiment II.

The events files hold no clock problem that bears on the claims, since only the accuracy of trials is
used. In Experiment I a third of the word trials are of `trial_type` 4, an "irrelevant condition", which
the paper does not mention; they are left out.
'''
S=json.loads('{}')
def a(i,o,t): R[i]={'r':'reproduced','p':'partially reproduced','n':'not reproduced'}[o]+'.** '+t
a('exp1-ln-proficiency','r','In the final sample the basic group scores 52.67 and the advanced 88.13, both within tolerance, and the difference is significant (p = 1e-06). Two basic subjects have no score.')
a('exp1-groups-matched','r','Age (p = 0.57), L1 proficiency (p = 0.65) and sex (p = 0.59) do not differ between the groups. IQ is not in the dataset and was not tested.')
a('exp2-ln-proficiency','n','Ln rises from 58.00 to 60.84 in the final sample, both within tolerance, but the change is not significant (p = 0.32), nor over all 24 (p = 0.68). L1 does not change (p = 0.56). The deposited column is suspect: the last eight subjects all have 46 after training. Without them the increase is significant (58.00 to 66.14, p = 0.00046). The failure is therefore likely one of the deposited scores, not of the paper.')
a('exp1-accuracy-interaction','r','The Group x Language interaction is significant (F(1,27) = 29.92, p = 8.6e-06), the advanced group is more accurate in Ln (84.3 against 70.9 percent, one-sided p = 0.0013), and L1 does not differ (p = 0.71). Every sample and both treatments of blank runs agree.')
a('exp2-accuracy-language-modality','r','Accuracy is higher in L1 than in Ln (93.5 against 66.6 percent, p = 2.2e-14) and for reading than for speech (82.9 against 77.2, p = 1.3e-05). All 19 subjects show both differences.')
a('fig2a-modality-differences','p','Production is more left lateralized than reading (rank-sum p = 1.3e-06) and speech (p = 3.6e-11). Reading against speech does not reach 0.05 under either test (signed rank p = 0.096, rank sum p = 0.077). It does if the 2 SD rule is applied strictly in place of the marks (0.036 and 0.038).')
a('fig2b-modality-differences','r','All three comparisons are significant under both tests, with production more left lateralized. The rank-sum W are 1099, 729.5 and 3840, the values the paper prints.')
a('fig2a-comprehension-variable-production-left','n','Group means fit the claim: reading and speech are bilateral and production is left under both readings. But the LIs do not reach the bounds of the full range (reading -0.69 to 0.75, speech -0.47 to 0.61), and production is not more tightly distributed than speech (SD 0.2698 against 0.2693 over both languages), so the criterion for a partial result is missed too, by very little.')
a('fig2b-comprehension-variable-production-left','r','Reading spans -0.80 to 0.89 and speech -0.85 to 0.86. Under reading (a), mean and SD, both are bilateral and production is left in both languages. Under (b), speech in L1 (mean -0.29) is right lateralized, not bilateral. With all values kept, or with the final sample only, the claim is not fully met.')
a('l1-laterality-differs-between-experiments','r','With comprehension pooled, L1 differs between the experiments by 0.281 in mean and 0.353 in median (before training), and Ln by 0.108 and 0.000. L1 is more left lateralized in Experiment I. Both readings of the times and all selections agree.')
a('fig3a-l1-ln-correlation-reverses','r','r is positive in the basic group for reading (0.43), speech (0.05) and production (0.24), and in the advanced group negative for reading (-0.59) and speech (-0.22) and positive for production (0.21). Only the reading correlation of the advanced group is significant on its own (p = 0.025).')
a('fig3b-l1-ln-correlation-reverses','n','r goes from 0.21 to -0.36 for reading and from 0.20 to -0.25 for speech, as claimed, but production also turns negative, from 0.22 to -0.07. The criterion is judged on signs, and that last r is indistinguishable from 0 (p = 0.81). With every deposited value kept it is 0.12 and the claim is reproduced.')
a('fig3a-q-reading-speech-production','r','Cohen\'s q is 1.139 for reading, 0.280 for speech and 0.030 for production. The sizes are large, medium and small under the nearest-benchmark reading (b). Under (a), speech is small. With every value kept the order fails.')
a('fig3b-q-reading-speech-production','r','Cohen\'s q is 0.590 for reading, 0.456 for speech and 0.290 for production, which is large, medium and small under reading (a). Under (b), speech is large and production medium.')
a('fig4a-ldi-increase','r','For the absolute L1 to Ln difference, reading (b), the advanced group is higher across modalities (p = 0.036), in reading (p = 0.020) and in production (p = 0.045), and speech does not differ (p = 0.88). The signed index of Figure 4 does not show this (across modalities p = 0.79). With sub-25\'s unmarked outlier also out, W is 584.5, 41, 88 and 53.5, the values the paper prints.')
a('fig4b-ldi-increase','r','For the absolute difference, reading (b), values rise after training across modalities (p = 0.045) and in reading (p = 0.0084), and not significantly in speech (p = 0.28) or production (p = 0.33). V is 374.5, 15, 53 and 78, the values the paper prints. For the signed index the test across modalities gives p = 0.071.')
a('fig4a-d-reading-speech-production','p','With the difference of medians, the absolute d is ordered as claimed (1.391, 1.140, 0.569), but the sizes are large, large and medium, and the change in production is a decrease. With means the order fails (0.764, 0.382, -1.001).')
a('fig4b-d-reading-speech-production','p','d is ordered reading, speech, production under every divisor, but speech is small in all of them (0.145 to 0.238), not medium.')
a('exp2-hemisphere-switches','p','7 of 15 subjects switch from the same to opposite hemispheres in reading, 4 of 17 in speech and 1 of 15 in production, where the paper has none.')
a('exp2-dissociation-maintained','p','13 of 17 pairs with opposite sides before training keep them (reading 7 of 7, speech 5 of 7, production 1 of 3). Pairs on the same side move apart (median change 0.195 in the absolute difference and 0.230 in the signed index, 30 pairs), most in reading.')
a('fig5ia-comprehension-production-differ','r','Comprehension and production differ in the basic (MANOVA p = 0.00036) and the advanced group (p = 1.6e-08), and by the ANOVA-type statistic. On ranks, and with sub-25\'s unmarked outlier out, that statistic is 11.73 and 22.96, the F values the paper prints.')
a('fig5ib-comprehension-production-differ','r','Comprehension and production differ before (MANOVA p = 2.9e-07) and after training (p = 4.7e-13). The rank version of the ANOVA-type statistic is 21.67 and 38.94, the F values the paper prints.')
a('fig5ia-comprehension-production-dissociate','p','The index is higher in the advanced group and distances are larger (p = 1.5e-10 over all pairs), but the increase is 5702% or 2008%, not 1042%. The angle in the basic group is only 2 to 5 degrees, so the percentage is unstable: across selections it runs from 606% to 7280%.')
a('fig5ib-comprehension-production-dissociate','r','With the robust ellipse, reading (b), the index rises by 43.62%, within the tolerance of 47.38%, and distances are larger after training (p = 9.3e-14). With the sample covariance, reading (a), the index falls by 58.07%, so the result rests on how the ellipse is fitted.')
a('fig5iia-reading-speech-same','r','Reading and speech do not differ in the basic (p = 0.23) or the advanced group (p = 0.83). The centroids are 0.229 and 0.104 apart.')
a('fig5iib-reading-speech-same','r','Reading and speech do not differ before (p = 0.22) or after training (p = 0.074). The centroids are 0.228 and 0.348 apart, so they move apart.')
a('fig5iia-reading-speech-converge','r','With the robust ellipse the index falls by 89.60%, within the tolerance of 87.27%, and distances do not differ significantly (p = 0.068 and 0.061). With the sample covariance it falls by 76.06%, just outside. The median distance is slightly larger in the advanced group, so only the index shows convergence.')
a('fig5iib-reading-speech-converge','n','The index falls by 55.75% or 74.15%, not 27.13%, because the angle between the ellipses shrinks. Distances between reading and speech points grow after training (median 0.628 to 0.712, p = 0.0031), the reverse of the claim, and the centroids also move apart (0.228 to 0.348).')
SUM={'exp1-rt-language':'blocked, data missing','exp2-rt-training':'blocked, data missing','exp1-fluency-interaction':'blocked, data missing','exp2-fluency-language':'blocked, data missing'}
import re,subprocess
ids=re.findall(r'^- id: (\S+)',open('../../claims/gurunandan-2020.yaml').read(),re.M)
out={k:v.split('.**')[0] for k,v in R.items() if not k.startswith('_')}
R['_summary']='''## Summary

| Claim | Outcome |
|---|---|
'''+'\n'.join(f'| {i} | {out.get(i,SUM.get(i))} |' for i in ids)+'''

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**How the analysis differs from the paper's.**

- LIs are the authors' own and were not recomputed from the images.
- LIs marked as outliers are left out, as the datasets' README says the authors did. The paper does not
  mention it. Outcomes that change under another selection are marked in the record as resting on it.
- Reading and speech accuracy in Experiment I leave out the `trial_type` 4 trials.
- The paper names signed-rank tests for Figure 2, but its W values for Experiment II are those of the
  rank-sum test. The tests of Figure 4 give the printed W and V on the absolute L1 to Ln difference, not on
  the signed index.

**What was found about the datasets.**

- `Ln_ses-02` in ds003545 is 46 for each of the last eight subjects.
- ds003545 lacks images of one session for four subjects who have LIs. In ds003542 one events file holds
  only its header, and sub-32 has comprehension images without events.
- Response times, fluency scores and IQ are not in the datasets.
- One LI beyond 2 SD is not marked as an outlier, and two within 2 SD are marked.
- One subject's six comprehension runs have no correct response at all, and `correct` does not separate a
  wrong response from none.
- The final samples are not labelled, and ages, sexes and one course level differ from the paper.
- Seven of the 19 adolescents were scanned on a Prisma. The paper names only a Trio.
'''
json.dump(R,open(os.environ['TMPDIR']+'/results.json','w'))
json.dump(out,open(os.environ['TMPDIR']+'/outc.json','w'))
PY
. $TMPDIR/v/bin/activate
cat > requirements.in <<'E'
matplotlib
numpy
openpyxl
pandas
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: gurunandan-2020
type: reproduction
title: Lateralization and plasticity of language systems in language learners (Gurunandan et al. 2020)
description: Tests the findings of Gurunandan, Arnaez-Telleria, Carreiras and Paz-Alonso (2020) on
  OpenNeuro ds003542 (adults learning Basque) and ds003545 (adolescents learning English before and
  after training). It uses the laterality indices the authors deposited, the proficiency scores and
  the comprehension events files. Response times and fluency scores are not in the datasets.
license: Apache-2.0
notebooks:
- path: reproduce_gurunandan_2020.ipynb
  title: Reproducing Gurunandan et al. (2020) from ds003542 and ds003545
  runtime_minutes: 1
helpers:
- laterality.py
related:
- id: openneuro:ds003542/1.0.0
  relation: uses_data
- id: openneuro:ds003545/1.0.0
  relation: uses_data
- id: doi:10.1523/jneurosci.0851-20.2020
  relation: reproduces
E
python $TMPDIR/build.py; cd ../..; python tools/entry.py lock entries/gurunandan-2020 2>&1 | tail -3
(cd entries/gurunandan-2020; jupyter nbconvert --to notebook --execute --output-dir $TMPDIR/o reproduce_gurunandan_2020.ipynb 2>&1 | grep -i error; python $TMPDIR/show.py $TMPDIR/o/reproduce_gurunandan_2020.ipynb > $TMPDIR/out2.txt; sed -n 1,20p $TMPDIR/out2.txt; diff $TMPDIR/out.txt $TMPDIR/out2.txt | grep '^>' | grep -v 'float' | head -60)
python - <<'E'
import json,urllib.request
q={'query':'{dataset(id:"ds003545"){snapshots{tag created}}}'}
print(urllib.request.urlopen(urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps(q).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})).read())
E
```

```
wrote gurunandan-2020/requirements.lock.txt (Python 3.13, with hashes)
##### None
Experiment I, ds003542 version 1.0.0: 1344 files, 34 participants, 180 LI rows, 179 comprehension events files with rows
    participants.tsv 0c6c69b41d9ad02e1a3e6e7be3b466fc9615263b
    participants.json ed985465ad368df9cff37928fa550b36911632a0
    derivatives/JNeuro_LI_data_experiment1.xlsx MD5E-s23745--ff64c1835c94f942ccb149e03ee4a2a5.xlsx
    derivatives/mask/language.hdr MD5E-s352--4f8f8a3f02b3a69e9655c893cc3f8487.hdr
    derivatives/mask/language.img MD5E-s3610516--872990630b875c514888c81147fabef4.img
    180 task-comp events.tsv files, SHA-1 of their sorted ids joined by newlines: 6989b5bb5e8f943ea5f386c67a181003c2a1e194
Experiment II, ds003545 version 1.0.0: 1574 files, 24 participants, 244 LI rows, 184 comprehension events files with rows
    participants.tsv c0d12cc26fef70563827eb77df9eaf7228743d07
    participants.json b8db49ffba0c405a286f148d126041b8d1480652
    derivatives/JNeuro_LI_data_experiment2.xlsx MD5E-s26329--b08a213d71fd96b06fb5f4a087e7411a.xlsx
    derivatives/mask/language.hdr MD5E-s352--4f8f8a3f02b3a69e9655c893cc3f8487.hdr
    derivatives/mask/language.img MD5E-s3610516--872990630b875c514888c81147fabef4.img
    184 task-comp events.tsv files, SHA-1 of their sorted ids joined by newlines: ebff6d7030980d950f0a0bfb0b97573b51b5cb7b

##### ['sanity']

Experiment I. LI values per cell (n, mean, SD, min, max; scale +1 left to -1 right)
[... 51 more lines not kept]
```

**Agent**

Both datasets have only one published snapshot. Now I'll write the attempt record and README, then run the official check, run and handover.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'PY'
import json,os,yaml,re
T=os.environ['TMPDIR']; R=json.load(open(T+'/results.json'))
R['_header']=R['_header'].replace("1.0.0 is the version this attempt was given for both; for ds003542 the archive\nlists no other.","1.0.0 is the only published snapshot of each.")
assert 'only published snapshot' in R['_header']
json.dump(R,open(T+'/results.json','w'))
out=json.load(open(T+'/outc.json')); NB='reproduce_gurunandan_2020.ipynb'
ids=re.findall(r'^- id: (\S+)',open('claims/gurunandan-2020.yaml').read(),re.M)
SEL='The paper mentions no exclusion of outliers. LIs marked yellow are left out, because derivatives/README of both datasets says they "were excluded from analyses and figures".'
LI='The LIs are those the authors deposited. They were not recomputed from the images.'
RT='The dataset holds no response times. The comprehension events files have onset, duration, trial_type and correct, and no other file holds behaviour. The paper names no other place for them.'
FL='The dataset holds no fluency scores, responses or recordings. The production events files have only onset, duration and trial_type. The paper names no other place for them.'
IQ='IQ is not in participants.tsv and could not be tested.'
SAMPLE='The final sample is not labelled. It is taken as the subjects with {} LI rows, whose counts match the paper.'
BEH='Trials without a response count as errors, since the files code both as 0; the other reading of block BEHAVIOR, point 3, cannot be run.'
sens={ # outcomes that change with the selection
'fig2a-modality-differences':'With the 2 SD rule applied strictly in place of the marks the outcome is reproduced; under the other selections it stays partial.',
'fig2a-comprehension-variable-production-left':'With the 2 SD rule applied strictly, production is less spread than speech over both languages (SD 0.2698 against 0.2778), which would make the claim partially reproduced.',
'fig2b-comprehension-variable-production-left':'With every value kept the outcome is not reproduced, and with only the 19 of the final sample partially reproduced.',
'fig3b-l1-ln-correlation-reverses':'With every value kept the outcome is reproduced (production r 0.12 after training).',
'fig3a-q-reading-speech-production':'With every value kept the outcome is not reproduced, as the order fails.',
'fig3b-q-reading-speech-production':'With only the 19 of the final sample the outcome is not reproduced.',
'fig4a-ldi-increase':'With every value kept the outcome is not reproduced.',
'fig4b-ldi-increase':'With only the 19 of the final sample the outcome is not reproduced; the printed V are those of all deposited subjects.',
'fig5ib-comprehension-production-dissociate':'With every value kept, or only the 19 of the final sample, the outcome is partially reproduced.',
'fig5iia-reading-speech-converge':'With every value kept the outcome is partially reproduced.'}
Q=' Question for the authors: which LIs were left out of the tests, and by what rule?'
extra={
'exp1-groups-matched':[IQ,SAMPLE.format('comprehension')],
'exp1-ln-proficiency':[SAMPLE.format('comprehension'),'Two of the 14 basic subjects (sub-26, sub-27) have no score.'],
'exp2-ln-proficiency':[SAMPLE.format('production')],
'exp1-accuracy-interaction':[BEH,SAMPLE.format('comprehension')+' All 29 have complete data, where the printed degrees of freedom imply 28.','Trials of trial_type 4, described only as an irrelevant condition, are left out. The paper describes 48 stimuli per run; 32 are of types 1 and 2.','Accuracy is averaged over modalities for the post hoc tests, as block BEHAVIOR, point 4, says.'],
'exp2-accuracy-language-modality':[BEH,SAMPLE.format('production')+' All 19 have complete data, where the printed degrees of freedom imply 18.'],
'fig4a-d-reading-speech-production':['The divisor of d is not given in the paper. Both readings of the criterion are shown.'],
'fig4b-d-reading-speech-production':['The divisor of d is not given in the paper. The three readings of the criterion are shown.'],
'fig5ia-comprehension-production-differ':['The ANOVA-type statistic of reading (b) is the two-sample form of Brunner, Dette and Munk, run on values and on ranks. The paper does not name it.'],
'fig5ib-comprehension-production-differ':['The ANOVA-type statistic of reading (b) is the two-sample form of Brunner, Dette and Munk, run on values and on ranks. The paper does not name it.'],
}
ELL='How the ellipse is estimated is open. The robust fit is a multivariate t with 5 degrees of freedom, the default of common plotting software; the sample covariance is shown beside it.'
for i in ids:
    if i.startswith('fig5') and ('dissociate' in i or 'converge' in i): extra[i]=[ELL]
more={
'exp2-ln-proficiency':' The mean before training equals Table 1 exactly; the mean after is 60.84 against 62.89 printed. See the finding on Ln_ses-02.',
'exp2-hemisphere-switches':' One LI is nearly 0 (sub-04 before training, reading in Ln, -3.2e-05), so its side is uncertain; it counts as opposite before.',
'fig2a-modality-differences':' The printed W (421 for reading and 824 for speech against production) are close to the rank-sum values found here with the two labels exchanged (786 to 787 for reading, 413.5 to 419 for speech). The printed 1998.5 for reading against speech is not matched by any selection (1741.5 to 1895.5).',
'fig4a-ldi-increase':' The printed p-values are one-sided ones (0.013, 0.008 and 0.0225 with that value out); two-sided tests are used here.',
'fig4b-ldi-increase':' The printed p-values for the first three tests are one-sided ones (0.022, 0.0042, 0.142 here).',
}
meas={'exp1-ln-proficiency':[52.67,88.13],'exp2-ln-proficiency':[58.0,60.84],'fig5ia-comprehension-production-dissociate':5702.1,'fig5ib-comprehension-production-dissociate':43.62,'fig5iia-reading-speech-converge':89.6,'fig5iib-reading-speech-converge':55.75}
O=[]
for i in ids:
    if i not in out:
        rt=i in('exp1-rt-language','exp2-rt-training')
        O.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notes=RT if rt else FL,notebook=NB,output='finding-no-response-times')); continue
    o=dict(claim=i,outcome=out[i].replace(' ','_'),notebook=NB,output='claim:'+i)
    if i in meas: o['measured']=meas[i]
    n=R[i].split('.** ')[1]+more.get(i,''); d=list(extra.get(i,[]))
    if i.startswith(('fig','l1','exp2-hem','exp2-diss')): d=[LI,SEL]+d
    if i in sens: 
        o['assumed']=True; n+=' '+sens[i]+Q; d[1]=SEL+' This is an assumption about the paper\'s analysis; every selection is shown in the notebook.'
    o['notes']=n
    if d:o['deviations']=d
    O.append(o)
I,II='openneuro-ds003542','openneuro-ds003545'
def D(k,s,sev,ds,cell,about=None):
    f=dict(kind=k,statement=s,severity=sev,datasets=ds,notebook=NB,output='finding-'+cell)
    if about:f['about']=about
    return f
def P(k,s,about=None):
    f=dict(kind=k,statement=s)
    if about:f['about']=about
    return f
F=[
D('metadata_error','In participants.tsv, Ln_ses-02 is 46 for each of the last eight subjects (sub-17 to sub-24), whose scores before training run from 40 to 75. It looks like one value filled down the column. In the 19 subjects whose mean before training equals Table 1 exactly (58.00), the mean after is 60.84 where the paper prints 62.89, and the increase the paper reports is not significant. Without the eight it is.','critical',[II],'ln-after-repeated'),
D('data_missing','Neither dataset holds response times or fluency scores, so four of the paper\'s behavioural findings cannot be tested. ds003542 also lacks the IQ scores on which the paper says its groups were matched.','major',[I,II],'no-response-times'),
D('data_missing','In ds003545, 11 functional runs of session 1 are missing for sub-15, sub-17, sub-21 and sub-23, although the LI workbook has values for them, and sub-24 has images for one session only and no events. In ds003542, sub-16 compL1 run-3 events holds only its header, sub-32 has comprehension images without events, and sub-34 has two functional runs and no events. The events of ds003545 sub-08 ses-02 prodLn run-1 stop after 24 of 37 rows.','major',[I,II],'missing-files'),
D('metadata_error','The derivatives README says LIs beyond 2 SD are marked yellow. In the Experiment I workbook sub-25, reading in Ln (-0.30, z = -2.25), is not marked, while the speech values in Ln of sub-22 (z = -1.77) and sub-10 (z = 0.08) are. With sub-25 also out, the tests of Figure 4A give the W the paper prints (584.5 and 41, against 613.5 and 47 with the marks alone). The Experiment II marks follow the rule.','minor',[I],'outlier-marks'),
D('metadata_insufficient','In the comprehension events, correct is 0 for a wrong response and for no response alike. Sub-28 of ds003542 has no correct response in any of six runs, and one modality of one run has none for sub-13 (ses-01) and sub-14 (ses-02) of ds003545, which suggests that responses were not recorded.','minor',[I,II],'responses-not-recorded'),
D('selection_undocumented','Nothing labels the subjects of the paper\'s final samples (29 and 19) or those left out for head motion. The LI workbooks hold 32 subjects for production in Experiment I and 21 for comprehension in Experiment II.','minor',[I,II],'participants','data'),
D('metadata_error','Demographics differ from the paper. In ds003545 all ages are 16 or 17 (final sample mean 16.2, paper 17.2). In ds003542 the 15 advanced subjects are 10 F and 5 M (paper 8 and 7), and participants.json gives their course level as C2 (paper C1).','minor',[I,II],'participants'),
P('methods_unavailable','Questions for the authors. (1) Were LIs beyond 2 SD left out of all tests, as the datasets\' README says and the paper does not, and by which rule for the speech values of sub-22 and sub-10? (2) Which test is the one-way MANOVA with fractional degrees of freedom? The printed F values are those of a rank-based ANOVA-type statistic. (3) How were the ellipses of the joint distribution difference fitted? The sign of the change in Experiment II depends on it. (4) What is the divisor of Cohen\'s d in Figure 4, and is d taken on the signed index?'),
P('paper_inconsistency','The tests the paper names are not always those its numbers come from. The Figure 2 tests are called signed-rank tests of paired samples, but the printed W for Experiment II (1099, 729.5, 3840) are rank-sum values. The W and V of Figure 4 are those of the absolute L1 to Ln difference, while the figure plots the signed index, and most of their p-values are one-sided without saying so.'),
P('paper_inconsistency','The paper reports that reading and speech converge after training with a significant change in cluster separation. On the deposited LIs of Experiment II the distances between reading and speech points and between their centroids grow after training.'),
P('paper_inconsistency','The final sample of Experiment II is given as 19, but the printed statistics for reading and speech laterality are matched only with all 21 subjects of the deposited workbook, and Table 1 gives paired tests with 23 degrees of freedom.'),
P('other','The Methods name one scanner, a Siemens Trio. In ds003545, 11 of the 24 adolescents, 7 of the 19 in the final sample, were scanned on a Prisma in both sessions, as participants.tsv and the image sidecars say.','paper'),
]
rec=dict(schema_version=3,id='gurunandan-2020-01',
 datasets=[dict(archive='openneuro',id=d,version='1.0.0',doi=f'10.18112/openneuro.{d}.v1.0.0',relation='primary') for d in('ds003545','ds003542')],
 paper='doi:10.1523/jneurosci.0851-20.2020',date='2026-12-31',entry='gurunandan-2020',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52966593543')),
 outcomes=O,findings=F)
class Dm(yaml.SafeDumper): pass
Dm.ignore_aliases=lambda *a:True
open('attempts/gurunandan-2020-01.yaml','w').write(yaml.dump(rec,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
tab='\n'.join(f"| {i} | {o['outcome'].replace('_',' ').capitalize()}{' (data missing)' if o['outcome']=='blocked' else ''} |" for i,o in zip(ids,O))
open('entries/gurunandan-2020/README.md','w').write(f'''# Gurunandan et al. (2020) from OpenNeuro ds003542 and ds003545

Tests the findings of [Gurunandan et al. (2020)](https://doi.org/10.1523/jneurosci.0851-20.2020) on
[ds003542](https://openneuro.org/datasets/ds003542/versions/1.0.0) (Experiment I, adults learning
Basque) and [ds003545](https://openneuro.org/datasets/ds003545/versions/1.0.0) (Experiment II,
adolescents scanned before and after English training).

| Claim | Outcome |
|---|---|
{tab}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The laterality indices are the authors' own, from the datasets' `derivatives/` folders. They were
not recomputed from the images. Ten outcomes depend on which outlying values are left out or which
subjects are used; the notebook gives every claim's outcome under five selections.

Checks made: the range of the laterality indices, their marks against the 2 SD rule, group labels
across files, the paper's sample sizes and Table 1, trials per run, missing files, the scanner of
each session, and that the language mask covers both hemispheres.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gurunandan-2020-01.yaml`](../../attempts/gurunandan-2020-01.yaml).

- `reproduce_gurunandan_2020.ipynb`: the analysis. It takes under a minute.
- `laterality.py`: loading of the indices, scores and events, and the measures and tests of the
  paper. Other notebooks on these datasets can import it.
''')
import collections; print(collections.Counter(o['outcome'] for o in O),sum('assumed' in o for o in O))
PY
(cd entries/gurunandan-2020 && python $TMPDIR/build.py)
grep -rniE "—|\brather\b" entries/gurunandan-2020/*.{md,py,ipynb,yaml} attempts/gurunandan-2020-01.yaml | cut -c1-200
time python tools/entry.py all entries/gurunandan-2020 2>&1 | tail -15; python tools/entry.py handover entries/gurunandan-2020; git status --short | head; date -u
```

```
Counter({'reproduced': 18, 'partially_reproduced': 6, 'not_reproduced': 4, 'blocked': 4}) 10
Installed kernelspec registry-gurunandan-2020 in executed/gurunandan-2020/.venv/share/jupyter/kernels/registry-gurunandan-2020
0 error(s)
pass  reproduce_gurunandan_2020.ipynb  (23 s)

real	0m39.000s
user	0m21.275s
sys	0m2.836s
wrote executed/gurunandan-2020/handover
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
Thu Dec 31 13:09:02 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; sed -i 's/^import yaml$/import yaml/' /dev/null 2>/dev/null; python - <<'E'
import yaml
p='attempts/gurunandan-2020-01.yaml'; r=yaml.safe_load(open(p))
for o in r['outcomes']:
    if o['claim']=='fig4a-ldi-increase':
        a='The printed p-values are one-sided ones (0.013, 0.008 and 0.0225 with that value out)'; assert a in o['notes']
        o['notes']=o['notes'].replace(a,'The printed p-values (0.013, 0.007 and 0.022) are close to one-sided ones (0.0132, 0.0082 and 0.0225 with that value out)')
f=r['findings'][2]; a='sub-24 has images for one session only and no events'; assert a in f['statement']
f['statement']=f['statement'].replace(a,'sub-24 has functional images for one session only and no events')
class D(yaml.SafeDumper): ignore_aliases=lambda *a:True
open(p,'w').write(yaml.dump(r,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
E
python $TMPDIR/show.py executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb | grep -v '^$' > $TMPDIR/o3.txt; diff <(grep -v '^$' $TMPDIR/out2.txt) $TMPDIR/o3.txt && echo identical-outputs
python tools/entry.py check entries/gurunandan-2020 | tail -3; git status --short entries attempts claims questions; ls -R executed/gurunandan-2020/handover; date -u
```

```
388c388,389
< marked+rule  change of the index: {'(a) covariance': 1346.0, '(b) robust t': 847.5} ; angle in the basic group: {'(a) covariance': 7.1, '(b) robust t': 10.9}
---
> marked+rule  change of the index:
>  {'(a) covariance': 1346.0, '(b) robust t': 847.5} ; angle in the basic group: {'(a) covariance': 7.1, '(b) robust t': 10.9}
0 error(s)
?? attempts/gurunandan-2020-01.yaml
?? entries/gurunandan-2020/
executed/gurunandan-2020/handover:
gurunandan-2020.yaml
laterality.py
reproduce_gurunandan_2020.ipynb
Thu Dec 31 13:09:25 UTC 2026
```

**Agent**

The attempt on gurunandan-2020 is finished and handed over: 18 claims reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. The entry passes its checks and ran from a clean environment, and I have not verified my own work. One data problem matters most: the after-training English scores in ds003545 look corrupted.

## 1. Outcomes

An asterisk marks an outcome that depends on which laterality indices (LIs) are left out or which subjects are used (`assumed: true`, 10 claims).

| Claim | Outcome |
|---|---|
| exp1-ln-proficiency | Reproduced (52.67 and 88.13) |
| exp1-groups-matched | Reproduced; IQ is not in the data |
| exp2-ln-proficiency | Not reproduced (58.00 to 60.84, p = 0.32); the scores look faulty |
| exp1-accuracy-interaction, exp2-accuracy-language-modality | Reproduced |
| exp1-rt-language, exp2-rt-training, exp1-fluency-interaction, exp2-fluency-language | Blocked, `data_missing` |
| fig2a-modality-differences* | Partial; reading against speech p = 0.077 |
| fig2b-modality-differences | Reproduced; printed W values matched exactly |
| fig2a-comprehension-variable-production-left* | Not reproduced; the range falls short of the bounds |
| fig2b-comprehension-variable-production-left* | Reproduced |
| l1-laterality-differs-between-experiments | Reproduced |
| fig3a-l1-ln-correlation-reverses | Reproduced |
| fig3b-l1-ln-correlation-reverses* | Not reproduced; production r is -0.07 after training |
| fig3a-q-reading-speech-production*, fig3b-q-reading-speech-production* | Reproduced |
| fig4a-ldi-increase*, fig4b-ldi-increase* | Reproduced, on the absolute L1 to Ln difference |
| fig4a-d-reading-speech-production, fig4b-d-reading-speech-production | Partial; the order holds, the sizes do not |
| exp2-hemisphere-switches | Partial; 7, 4 and 1 switches, where the paper has none in production |
| exp2-dissociation-maintained | Partial; 13 of 17 pairs |
| fig5ia-comprehension-production-differ, fig5ib-comprehension-production-differ | Reproduced |
| fig5ia-comprehension-production-dissociate | Partial; the rise is 5702% or 2008%, not 1042% |
| fig5ib-comprehension-production-dissociate* | Reproduced (43.6%), only with the robust ellipse fit |
| fig5iia-reading-speech-same, fig5iib-reading-speech-same | Reproduced |
| fig5iia-reading-speech-converge* | Reproduced (89.6%), only with the robust ellipse fit |
| fig5iib-reading-speech-converge | Not reproduced; distances grow after training |

## 2. Datasets, assumptions and questions

**Findings about the data**
- **Critical:** in ds003545, `Ln_ses-02` is 46 for each of the last eight subjects. Without them the increase in English is significant (p = 0.00046).
- **Major:** there are no response times, fluency scores or IQ in the files. In ds003545, 11 functional runs are missing for four subjects who have LIs. Several events files are missing, empty or cut short.
- **Minor:**
  - Three LI outlier marks in ds003542 do not follow the authors' own 2 SD rule.
  - Wrong responses and missing responses are coded the same.
  - The final samples are not labelled.
  - Some ages, sexes and one course level differ from the paper.

**Assumptions**
- I used the LIs the authors deposited and did not recompute them from the images.
- I left out the LIs marked yellow, because the datasets' README says the authors did; the paper does not mention this. The notebook shows every LI-based claim under five selections.
- I identified the final samples from which subjects have LIs. The counts match the paper, and Experiment II also matches Table 1 except the after-training score.

**Questions for the paper's authors**
1. Which LIs were left out, and by what rule?
2. Which test is the "MANOVA"? Its printed F values match a rank-based ANOVA-type statistic.
3. How were the ellipses in Figure 5 fitted?
4. What is the divisor of Cohen's d in Figure 4, and is d taken on the signed index?

I asked no questions of a reader.

## 3. Protocol points

1. **Exclusion rule found only in the dataset's README.** The protocol lists the paper and its code as method sources. I used the README, cited it, and marked an outcome as assumed where it changes the result.
2. **Several selections of the data.** The rule that any matching reading counts covers readings the criterion names, not data selections. I judged on one main selection and showed the others.
3. **Faulty column.** It is unclear whether a claim that fails on visibly bad data is `not_reproduced` or `blocked`. I used `not_reproduced` and explained why.
4. **`measured` when no reading matches.** The protocol covers only the case where several match. I gave the first reading listed.
5. **Finding cells.** They should load only what they need, but also be short. Mine need the notebook's loading cell first.
6. **File ids in the header.** With 364 comprehension events files, I printed the ids of the main files and one checksum over the rest.
7. **Wording in fig2a-comprehension-variable-production-left.** "Lower SD" does not say whether languages are pooled. I show both, and the outcome is the same on the main selection.

## 4. Runtime and failures

The notebook takes 23 seconds. The session ran from about 12:57 to 13:09 UTC. Early scripts had a few coding errors, all fixed; the final run had none. After it I corrected two sentences in the attempt record and re-ran only the check, which passes.

## End of run

34 turns, 12 minutes, $4.08 at API prices, result: success.
