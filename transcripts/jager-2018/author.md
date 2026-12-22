# jager-2018 · author · run 47016642739

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bnlcf313a.txt

Preview (first 2KB):
Thu Dec  3 02:07:28 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bnlcf313a.txt"
}
```

```
1	Thu Dec  3 02:07:28 UTC 2026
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
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/jager-2018.yaml; ls entries/fouke-2025; ls questions | head; ls attempts | grep jager; cat papers/datasets/jager-2018.yaml; ls targets | head; grep -rl tpehgt targets | head
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/baqtvytkk.txt

Preview (first 2KB):
10.1371-journal.pone.0202125.txt
# Claims for Jager et al. (2018), "Characterization and automatic classification of preterm and
# term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS
# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for
# sample entropy, median frequency and peak amplitude are lost in the flattened text; their
# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)
# and two text files of one example interval (S1, S2 File); only their captions are in the text,
# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,
# except the second "53 non-pregnant / 53 preterm" header of Table 6, which the Results show is
# the non-pregnant against term block. The paper links no code.
#
# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -150; wc -c docs/design.md docs/archives.md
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/baqtvytkk.txt"
}
```

```
1	10.1371-journal.pone.0202125.txt
2	# Claims for Jager et al. (2018), "Characterization and automatic classification of preterm and
3	# term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS
8	# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for
9	# sample entropy, median frequency and peak amplitude are lost in the flattened text; their
10	# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)
11	# and two text files of one example interval (S1, S2 File); only their captions are in the text,
12	# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,
13	# except the second "53 non-pregnant / 53 preterm" header of Table 6, which the Results show is
14	# the non-pregnant against term block. The paper links no code.
15	#
16	# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as
17	# PhysioNet tpehgt (doi:10.13026/C2166R): 26 30-min records of pregnant women (13 preterm records
18	# from eight pregnancies, 13 term records from ten pregnancies) and 5 30-min records of
19	# non-pregnant women. Each record holds three bipolar abdominal EHG signals, S1 (E2-E1, top
20	# electrodes), S2 (E2-E3, left electrodes) and S3 (E4-E3, lower electrodes), and an external
[... 1021 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "PhysioNet" -A40 docs/archives.md | head -120; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -60 entries/fouke-2025/omr.py
```

```
444:## PhysioNet
445-
446:- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
447-  Laboratory for Computational Physiology's repository of physiological
448-  signals and clinical data, named by its slug:
449-  `https://physionet.org/content/sleep-accel/1.0.0/` is
450-  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
451-  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
452:  from clinical studies. PhysioNet also holds software, challenges and
453-  models, and many projects are a resource with no single paper, so the
454-  registry's list, `targets/physionet.json`, is built from chosen slugs by
455-  `tools/build_physionet_targets.py`, which reads each project's metadata
456:  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
457-  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
458-  and a project's page gives its papers only as prose, so give the paper's
459-  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
460:  findings from the data, not PhysioNet's own citation (Goldberger et al.
461-  2000) and not only a data descriptor.
462-- **Open access only.** Every project has an access policy. Only `Open`
463-  projects are targets: anyone can read their files without an account. A
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/README.md | head -40; python -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'tpehgt' in json.dumps(x)];print(json.dumps(t,indent=1)[:6000])"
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
[... 370 more lines not kept]
```

**Agent**

Read the protocol and the claims file (26 claims; four rest on the separate TPEHG DB, `data: elsewhere`). Now looking at the dataset itself.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "import wfdb, numpy, scipy, sklearn; print(wfdb.__version__, sklearn.__version__)" ; python - <<'EOF'
import urllib.request
for p in ["RECORDS","ANNOTATORS","tpehgt_p001.hea","tpehgt_p006.hea","tpehgt_n001.hea"]:
    print("=====",p); print(urllib.request.urlopen("https://physionet.org/files/tpehgt/1.0.0/"+p).read().decode())
EOF
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import wfdb, numpy, scipy, sklearn; print(wfdb.__version__, sklearn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'wfdb'
===== RECORDS
tpehgt_n001
tpehgt_n002
tpehgt_n003
tpehgt_n004
tpehgt_n005
tpehgt_p001
tpehgt_p002
tpehgt_p003
tpehgt_p004
tpehgt_p005
tpehgt_p006
tpehgt_p007
tpehgt_p008
tpehgt_p009
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q wfdb numpy scipy pandas scikit-learn imbalanced-learn fsspec aiohttp requests matplotlib numba nbformat nbclient ipykernel 2>&1 | tail -3; python -c "import wfdb, imblearn, numba; print(wfdb.__version__, imblearn.__version__, numba.__version__)"
```

```
5.15.0 0.14.2 0.68.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import wfdb, numpy as np, collections
recs=[l.strip() for l in open('/dev/stdin')] if False else None
import urllib.request
recs=urllib.request.urlopen("https://physionet.org/files/tpehgt/1.0.0/RECORDS").read().decode().split()
for r in recs:
    a=wfdb.rdann(r,'atr',pn_dir='tpehgt/1.0.0')
    h=wfdb.rdheader(r,pn_dir='tpehgt/1.0.0')
    c=dict(x.split(None,1) if len(x.split(None,1))==2 else (x,'') for x in h.comments[1:])
    print(r,h.sig_len,c.get('RecType'),c.get('Gestation'),c.get('Rectime'),'|',list(zip(a.sample,a.aux_note,a.symbol)) [:30])
EOF
```

```
<stdin>:6: DeprecationWarning: rdann is deprecated; use read_annotations instead (see the migration guide). The legacy name will be removed in a future major release.
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n001.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n001' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n002.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n002' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n003.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n003' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n004.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n004' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n005.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_n005' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p001.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p001' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p002.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p002' as the path instead
<stdin>:6: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p003.atr' as the path instead
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_p003' as the path instead
<stdin>:6: FutureWarning:
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*; grep -n -i "non-pregnant\|dummy interval" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 120,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 210,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper && awk 'NR>=330' 10.1371-journal.pone.0202125.txt | grep -v '^$' | awk 'length($0)>60' | head -80
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bgh7c63rc.txt

Preview (first 2KB):
The highest values of the median of the PA per signal are in bold. Boxed are the highest ratios of the medians for the EHG signals and for TOCO signal. Bracketed are the averages of the medians for the signals with the highest ratios.
Fig 14 shows the overlaid normalized power spectra of the EHG signals S1, S2, S3, and TOCO signal of all 53 non-pregnant dummy intervals of the records of the TPEHGT DS. The major component in the frequency band B0 for the signals is the maternal respiration component. The intensity of the maternal heart activity in the frequency bands B1, B2, and B3, for the EHG signals is present, but weak. The pattern of low influence of the maternal heart in the EHG signals of non-pregnant women ( Fig 14 ) is very similar to the pattern for preterm nonlabor, preterm labor, and term labor, contraction and dummy , groups of pregnant women, but not to the pattern for the term nonlabor group of pregnant women (Figs 7 , 8 , 10 and 11 ). In addition, there is no obvious or isolated peak in the frequency bands B1, B2, and B3, for the TOCO signal, suggesting that there is no significant mechanical activity present due the influence of the maternal heart. ( S3 Fig also shows the normalized power spectra of the signals of the ninth non-pregnant dummy interval of the record tpehgt_n002 from Fig 3 . S1 File contains the filtered signals of the interval, while the S2 File contains the normalized power spectra of the filtered signals of the interval). All these observations regarding contraction and dummy intervals, and non-pregnant dummy intervals, suggest that the uterus responds strongly to maternal heart activity for term pregnancies in the nonlabor phase only.
Normalized power spectra of non-pregnant dummy intervals of signals 
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bgh7c63rc.txt"
}
```

```
1	The highest values of the median of the PA per signal are in bold. Boxed are the highest ratios of the medians for the EHG signals and for TOCO signal. Bracketed are the averages of the medians for the signals with the highest ratios.
2	Fig 14 shows the overlaid normalized power spectra of the EHG signals S1, S2, S3, and TOCO signal of all 53 non-pregnant dummy intervals of the records of the TPEHGT DS. The major component in the frequency band B0 for the signals is the maternal respiration component. The intensity of the maternal heart activity in the frequency bands B1, B2, and B3, for the EHG signals is present, but weak. The pattern of low influence of the maternal heart in the EHG signals of non-pregnant women ( Fig 14 ) is very similar to the pattern for preterm nonlabor, preterm labor, and term labor, contraction and dummy , groups of pregnant women, but not to the pattern for the term nonlabor group of pregnant women (Figs 7 , 8 , 10 and 11 ). In addition, there is no obvious or isolated peak in the frequency bands B1, B2, and B3, for the TOCO signal, suggesting that there is no significant mechanical activity present due the influence of the maternal heart. ( S3 Fig also shows the normalized power spectra of the signals of the ninth non-pregnant dummy interval of the record tpehgt_n002 from Fig 3 . S1 File contains the filtered signals of the interval, while the S2 File contains the normalized power spectra of the filtered signals of the interval). All these observations regarding contraction and dummy intervals, and non-pregnant dummy intervals, suggest that the uterus responds strongly to maternal heart activity for term pregnancies in the nonlabor phase only.
3	Normalized power spectra of non-pregnant dummy intervals of signals S1, S2, S3, and TOCO of the records of the TPEHGT DS.
4	## Normalized power spectra of non-pregnant dummy intervals of signals S1, S2, S3, and TOCO of the records of the TPEHGT DS.
5	Normalized power spectra of dummy intervals o
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Selected features and their ranks\|Classification performance results obtained\|The values of the two-sample" 10.1371-journal.pone.0202125.txt
```

```
499:Table 2 summarizes the significance of each of the extracted features in each of the frequency bands for signals S2, S3, and TOCO to separate preterm and term , contraction and dummy intervals of the TPEHGT DS. The SMOTE technique to equalize the number of samples in two separate classes increased the number of samples in preterm minority class from 47 to 53. The values of the two-sample t -test, p , and the values of the Bhattacaryya criterion, C B , with its ranks for individual features obtained from contraction and dummy intervals, are shown. The values of the C B are also shown in Fig 18 in the form of bar charts. According to the ranks of the features, the most significant individual features for classification appear to be the PA features from the frequency bands B1, B2, and B3, especially those from dummy intervals. The differences in the ranks, if calculated for each individual signal, and for both types of intervals, using the relative entropy criterion did not differ from the ranks of the Bhattacaryya criterion until the sixth place, in each case. ( S4 Fig summarizes the significance of each of the extracted features in each of the frequency bands for signals S2, S3, and TOCO, to also separate labor and nonlabor, contraction and dummy intervals of the TPEHGT DS. The SMOTE technique increased the number of samples in the labor minority class from 24 to 76).
501:The values of the two-sample t -test ( p values), and of the Bhattacaryya criterion, C B , with its ranks per group of signals, to separate preterm and term , contraction and dummy intervals of the TPEHGT DS.
503:## The values of the two-sample t -test ( p values), and of the Bhattacaryya criterion, C B , with its ranks per group of signals, to separate preterm and term , contraction and dummy intervals of the TPEHGT DS.
1065:Classification performance results obtained for preterm and term , nonlabor, and for preterm and term , contraction and dummy , intervals of the TPEHGT DS.
1067:## Classifi
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1245,1884p' 10.1371-journal.pone.0202125.txt | grep -v '^$' | tr '\n' '|' | head -c 6000; echo; echo ====; sed -n '2067,2706p' 10.1371-journal.pone.0202125.txt | grep -v '^$' | tr '\n' '|' | head -c 6000
```

```
## Selected features and their ranks to classify between preterm and term , and labor and nonlabor, contraction and dummy intervals of the TPEHGT DS.|TPEHGT DS|SFS (200 runs) (QDA algorithm)|53 preterm / 53 term|Signal S2|Signal S3|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (12)|-|2|-|9|-|1|3|10|11|-|-|12|5|-|-|6|4|-|-|-|8|7|Dummy intervals (12)|-|9|7|4|11|1|3|-|2|-|5|-|12|6|8|10|-|-|-|-|-|-|Signal S2|Signal TOCO|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (9)|-|1|-|-|-|2|6|-|7|-|-|4|8|5|3|-|-|9|-|-|-|-|Dummy intervals (11)|-|9|5|3|-|1|6|-|7|-|4|2|8|11|-|-|-|-|10|-|-|-|SFS (200 runs) (QDA algorithm)|76 labor / 76 nonlabor|Signal S2|Signal S3|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (12)|5|4|-|3|-|2|8|-|11|6|-|12|9|-|-|-|-|10|-|1|7|-|Dummy intervals (11)|-|-|9|7|-|11|1|-|2|4|8|-|-|3|-|-|5|-|-|6|10|-|Signal S2|Signal TOCO|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (10)|-|2|9|8|7|-|3|-|4|-|-|1|5|6|-|-|10|-|-|-|-|-|Dummy intervals (8)|-|6|-|-|-|8|1|-|3|-|-|5|7|4|-|-|2|-|-|-|-|-|The number of selected features per classification task are in brackets. The top three ranked features per classification task and combination of signals are in bold.|Table 5 shows the classification performance results obtained for preterm and term , contraction and dummy intervals, and for the labor and nonlabor, contraction and dummy intervals of the records of the TPEHGT DS. Basically, our goal here was to evaluate different aspects like: selection of intervals ( contraction or dummy ), selection of signals (EHG, or EHG and TOCO), and their influence on the classi
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>/dev/null
import wfdb, numpy as np, scipy.signal as ss
recs=[f"tpehgt_{c}{i:03d}" for c,n in [('n',5),('p',13),('t',13)] for i in range(1,n+1)]
D={}
for r in recs:
    rec=wfdb.rdrecord(r,pn_dir='tpehgt/1.0.0')
    D[r]=rec
    if r in('tpehgt_p001','tpehgt_n001'): print(r,rec.sig_name,rec.units,rec.adc_gain, rec.p_signal.std(0))
# duplicates: correlate raw EHG1 across all pairs over common length
names=list(D)
for i,a in enumerate(names):
    for b in names[i+1:]:
        x=D[a].d_signal[:,0].astype(float); y=D[b].d_signal[:,0].astype(float); L=min(len(x),len(y))
        c=np.corrcoef(x[:L],y[:L])[0,1]
        if abs(c)>0.5: print('corr',a,b,c)
# filter check
x=D['tpehgt_p006'].p_signal
for order in (2,4):
    b,a=ss.butter(order,[0.08,5],btype='band',fs=20)
    for ch in (0,2,4,6):
        y=ss.filtfilt(b,a,x[:,ch]); s=x[:,ch+1]
        print(order,ch,np.corrcoef(y,s)[0,1], np.std(y)/np.std(s), np.max(np.abs(y-s)))
EOF
```

```
Exit code 1
Thu Dec  3 02:09:20 UTC 2026
tpehgt_n001 ['EHG1', 'EHG1_Butter-4-bi-0.08-5', 'EHG2', 'EHG2_Butter-4-bi-0.08-5', 'EHG3', 'EHG3_Butter-4-bi-0.08-5', 'TOCO', 'TOCO_Butter-4-bi-0.08-5'] ['mV', 'mV', 'mV', 'mV', 'mV', 'mV', 'mV', 'mV'] [13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0] [0.06514998 0.02419609 0.04062046 0.0195233  0.05208337 0.01484477
 0.01486462 0.00669894]
tpehgt_p001 ['EHG1', 'EHG1_Butter-4-bi-0.08-5', 'EHG2', 'EHG2_Butter-4-bi-0.08-5', 'EHG3', 'EHG3_Butter-4-bi-0.08-5', 'TOCO', 'TOCO_Butter-4-bi-0.08-5'] ['mV', 'mV', 'mV', 'mV', 'mV', 'mV', 'mV', 'mV'] [819.0, 819.0, 819.0, 819.0, 819.0, 819.0, 819.0, 819.0] [0.1047751  0.03184647 0.0588554  0.02490001 0.09438689 0.01482067
 0.01105844 0.00343813]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF' 2>&1 | tail -40
import wfdb, numpy as np, scipy.signal as ss, pickle
recs=[f"tpehgt_{c}{i:03d}" for c,n in [('n',5),('p',13),('t',13)] for i in range(1,n+1)]
D={}
for r in recs:
    rec=wfdb.rdrecord(r,pn_dir='tpehgt/1.0.0')
    D[r]=rec.p_signal
pickle.dump(D,open('sig.pkl','wb'))
names=list(D)
for i,a in enumerate(names):
    for b in names[i+1:]:
        for ch in (0,6):
            x=D[a][:,ch]; y=D[b][:,ch]; L=min(len(x),len(y))
            c=np.corrcoef(x[:L],y[:L])[0,1]
            if abs(c)>0.5: print('corr',ch,a,b,c)
x=D['tpehgt_p006']
for order in (2,4):
    b,a=ss.butter(order,[0.08,5],btype='band',fs=20)
    for ch in (0,2,4,6):
        y=ss.filtfilt(b,a,x[:,ch]); s=x[:,ch+1]
        print(order,ch,np.corrcoef(y,s)[0,1], np.std(y)/np.std(s), np.max(np.abs(y-s)))
EOF
```

```
corr 0 tpehgt_t004 tpehgt_t006 -0.7505195763991939
corr 0 tpehgt_t004 tpehgt_t007 0.5393950313420006
corr 0 tpehgt_t004 tpehgt_t008 -0.5348914863959008
corr 0 tpehgt_t004 tpehgt_t009 0.8365814309095156
corr 0 tpehgt_t004 tpehgt_t010 -0.6463590456909439
corr 0 tpehgt_t004 tpehgt_t011 0.6734657036775581
corr 0 tpehgt_t004 tpehgt_t012 0.7183545756226606
corr 0 tpehgt_t004 tpehgt_t013 0.8362223381532917
corr 0 tpehgt_t005 tpehgt_t006 0.8477404203013663
corr 0 tpehgt_t005 tpehgt_t009 -0.8408430252387157
corr 0 tpehgt_t005 tpehgt_t010 0.9032317316490953
corr 0 tpehgt_t005 tpehgt_t011 -0.8924188387128396
corr 0 tpehgt_t005 tpehgt_t012 -0.6920124556508717
corr 0 tpehgt_t005 tpehgt_t013 -0.812272853339652
corr 0 tpehgt_t006 tpehgt_t009 -0.8470434340421842
corr 0 tpehgt_t006 tpehgt_t010 0.82109128523877
corr 0 tpehgt_t006 tpehgt_t011 -0.814394991483665
corr 0 tpehgt_t006 tpehgt_t012 -0.6967015747627461
corr 0 tpehgt_t006 tpehgt_t013 -0.8138386655984049
corr 0 tpehgt_t007 tpehgt_t013 0.5019281476776585
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF' 2>&1 | tail -40
import numpy as np, scipy.signal as ss, pickle
D=pickle.load(open('sig.pkl','rb'))
x=D['tpehgt_p006']
ch=2
s=x[:,ch+1]
def rep(tag,y):
    d=y-s; 
    seg=[np.corrcoef(y[i:i+3600],s[i:i+3600])[0,1] for i in range(0,36000,3600)]
    print(tag, np.round(seg,4))
b,a=ss.butter(4,[0.08,5],btype='band',fs=20)
rep('ba4',ss.filtfilt(b,a,x[:,ch]))
sos=ss.butter(4,[0.08,5],btype='band',fs=20,output='sos')
rep('sos4',ss.sosfiltfilt(sos,x[:,ch]))
rep('sos4 detr',ss.sosfiltfilt(sos,x[:,ch]-x[:,ch].mean()))
# what does spectrum ratio look like
f,P1=ss.welch(s,fs=20,nperseg=1024); f,P2=ss.welch(x[:,ch],fs=20,nperseg=1024)
for fi in [0.02,0.05,0.08,0.1,0.2,0.5,1,2,3,4,4.5,5,5.5,6,8]:
    k=np.argmin(abs(f-fi)); print(fi, round(10*np.log10(P1[k]/P2[k]),1))
EOF
```

```
ba4 [0.8028 0.9994 0.999  0.9989 0.9989 0.9976 0.9993 0.9989 0.9985 0.9071]
sos4 [0.8028 0.9994 0.999  0.9989 0.9989 0.9976 0.9993 0.9989 0.9985 0.9071]
sos4 detr [0.8028 0.9994 0.999  0.9989 0.9989 0.9976 0.9993 0.9989 0.9985 0.9071]
0.02 -19.9
0.05 -13.8
0.08 -6.0
0.1 -2.1
0.2 -0.0
0.5 -0.0
1 0.0
2 0.1
3 0.5
4 0.6
4.5 -1.2
5 -3.9
5.5 -4.9
6 -7.1
8 -6.9
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF' 2>&1 | tail -40
import numpy as np, scipy.signal as ss, pickle
D=pickle.load(open('sig.pkl','rb'))
res={2:[],4:[]}
for r in ['tpehgt_p006','tpehgt_t011','tpehgt_n002','tpehgt_p002','tpehgt_t003']:
    x=D[r]; m=slice(4000,len(x)-4000)
    for o in (2,4):
        b,a=ss.butter(o,[0.08,5],btype='band',fs=20)
        for ch in (0,2,4,6):
            y=ss.filtfilt(b,a,x[:,ch]); s=x[:,ch+1]
            res[o].append(1-np.corrcoef(y[m],s[m])[0,1])
for o in res: print(o, np.median(res[o]), np.max(res[o]))
EOF
```

```
2 0.004234743824304221 0.02952066280564225
4 0.0010060450144037114 0.021721176532300657
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF' 2>&1 | tail -40
import numpy as np, pickle
D=pickle.load(open('sig.pkl','rb'))
names=list(D); mx=[]
for i,a in enumerate(names):
    for b in names[i+1:]:
        for ch in (1,3,5,7):
            x=D[a][2000:30000,ch]; y=D[b][2000:30000,ch]
            c=np.corrcoef(x,y)[0,1]; mx.append(abs(c))
            if abs(c)>0.3: print(a,b,ch,c)
print('max abs corr filtered', max(mx))
EOF
```

```
max abs corr filtered 0.10573192821105448
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/jager-2018; date -u; cd $TMPDIR && . dev/bin/activate && python -c "
import scipy.spatial as sp, numpy as np, time
x=np.random.randn(1800)
for N in (1800,36000):
    x=np.random.randn(N); 
    t=time.time()
    for m in (3,4):
        E=np.lib.stride_tricks.sliding_window_view(x,m)[:N-3]
        tr=sp.cKDTree(E); c=tr.count_neighbors(tr,0.15*x.std(),p=np.inf)
    print(N,time.time()-t,c)
"
```

```
Thu Dec  3 02:10:44 UTC 2026
1800 0.017472028732299805 1965
36000 0.4397885799407959 101097
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/jager-2018/tpehgt.py",
 "content": "\"\"\"Loading and measures for the Term-Preterm EHG DataSet with Tocogram (PhysioNet tpehgt 1.0.0).\n\nJager, Libensek, Gersak (2018), \"Characterization and automatic classification of preterm and\nterm uterine records\", PLoS ONE, doi:10.1371/journal.pone.0202125.\n\nEach of the 31 records holds eight channels at 20 Hz in mV: the raw signals EHG1, EHG2, EHG3\nand TOCO (the paper's S1, S2, S3 and TOCO), and each of them filtered by the depositors\n(\"<name>_Butter-4-bi-0.08-5\"). The annotation file `atr` marks contraction intervals (BC to EC)\nand dummy intervals (BD to ED); the header comments give the record type, the week of delivery\n(`Gestation`) and the week of recording (`Rectime`). Files are streamed from PhysioNet at the\npinned version and checked against SHA256SUMS.txt; nothing is written to disk.\n\nWhere the parameters come from. The labels M1 to M9 and O1 to O9 are those of the claims file,\nclaims/jager-2018.yaml, which cites the paper for each.\n\n- Bands B0 to B3 (M1): Methods, \"Feature extraction technique and features\".\n- Filters (M2, O2): Methods, \"Proposed method for predicting preterm birth\": \"fourth-order\n  band-pass digital Butterworth filters ... applied bi-directionally\", one for 0.08 to 5.0 Hz\n  (R0-3) and one per band (R0 to R3), applied to the whole record before the intervals are cut.\n  `FILTER_ORDER` 4 is scipy's order of the band-pass design (four poles per band edge), reading\n  O2(a), which gives the stated roll-off of -80 dB per decade and agrees best with the\n  depositors' own filtered channels (shown in the notebook); order 2 is reading O2(b).\n- Sample entropy (M3, O1): Methods, \"Sample entropy\": m = 3, r = 0.15, a match when the\n  maximum absolute difference is at most r. Templates of length m and m + 1 are both taken from\n  the first N - m positions (Richman and Moorman), a standard choice. `R_MODE` \"std\" is reading\n  O1(a), r = 0.15 times the standard deviation of the segment, the usual convention of the\n  method the paper cites; \"abs\" is O1(b), r = 0.15 in the signal's units (mV).\n- Spectrum (M4, O3): Methods, \"Peak amplitude of normalized power spectrum\": Hanning window,\n  Fourier transform, power as the squared magnitude, moving average over 0.1 Hz, normalized by\n  the maximum from 0 to fs/2. The FFT length is not given (O3); the standard choice is the\n  segment length, with zero padding to the next power of two as a variant (`nfft=\"pow2\"`). The\n  moving average spans the odd number of bins nearest 0.1 Hz, centred, a standard choice. MF is\n  the frequency at which the cumulative power within the band reaches half of the band's total;\n  PA is the maximum of the normalized spectrum within the band; band edges are inclusive.\n- Labor groups (M5, O4): Results, \"Characterization ...\", paragraph 1: delivery within three\n  weeks of recording is labor. `labor_rule` \"<3\" or \"<=3\" are the readings of O4.\n- Bhattacharyya criterion (M7, O8): for one feature and two classes under a normal assumption,\n  (m1 - m2)^2 / (4 (v1 + v2)) + 0.5 ln((v1 + v2) / (2 sqrt(v1 v2))), the quantity MATLAB's\n  rankfeatures reports under this name (reading O8).\n- Balancing (M6, O5): SMOTE with k = 5 neighbours (imbalanced-learn), a standard choice, on the\n  features of the task as they are (not standardized), seeded per claim.\n- QDA (M8): class means and covariances, priors from the class counts; a ridge of 1e-9 times the\n  mean variance is added to each covariance only for numerical stability, a standard choice.\n- Feature selection (M9): Methods, \"Assessing separability ...\", paragraphs 2 and 3, as\n  `sfs_aggregate` describes.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport re\nimport warnings\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport scipy.signal as ss\nimport wfdb\nfrom scipy.spatial import cKDTree\n\nSLUG = \"tpehgt\"\nVERSION = \"1.0.0\"\nPN_DIR = f\"{SLUG}/{VERSION}\"\nBASE_URL = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\n# SHA-256 of SHA256SUMS.txt, from the registry's target list (targets/physionet.json).\nSUMS_SHA256 = \"d5af6dcab7758b1d053c8c26770e31a704db25f54b8f9415257b756b61c57dee\"\n\nFS = 20.0\nSIGNALS = [\"S1\", \"S2\", \"S3\", \"TOCO\"]\nRAW_CHANNEL = {\"S1\": \"EHG1\", \"S2\": \"EHG2\", \"S3\": \"EHG3\", \"TOCO\": \"TOCO\"}\nBANDS = {\"B0\": (0.08, 1.0), \"B1\": (1.0, 2.2), \"B2\": (2.2, 3.5), \"B3\": (3.5, 5.0)}\nFULL_BAND = (0.08, 5.0)\nFILTER_ORDER = 4\nSE_M, SE_R = 3, 0.15\nSMOOTH_HZ = 0.1\n# 11 features per signal: SE and MF in B0 to B3, PA in B1 to B3 (PA of B0 dropped), in the\n# column order of the paper's Tables 4 and 6.\nFEATURES = [\"SE_B0\", \"MF_B0\", \"SE_B1\", \"MF_B1\", \"PA_B1\", \"SE_B2\", \"MF_B2\", \"PA_B2\",\n            \"SE_B3\", \"MF_B3\", \"PA_B3\"]\n\nwarnings.filterwarnings(\"ignore\", category=FutureWarning, module=\"wfdb\")\nwarnings.filterwarnings(\"ignore\", category=DeprecationWarning)\n\n\n# ---------------------------------------------------------------- reading\n\ndef _read_bytes(path: str) -> bytes:\n    with fsspec.open(BASE_URL + path, \"rb\", block_size=2**20) as f:\n        return f.read()\n\n\ndef checksums() -> dict[str, str]:\n    \"\"\"SHA256SUMS.txt of the pinned version, itself checked against the target list.\"\"\"\n    data = _read_bytes(\"SHA256SUMS.txt\")\n    assert hashlib.sha256(data).hexdigest() == SUMS_SHA256, \"SHA256SUMS.txt differs\"\n    out = {}\n    for line in data.decode().splitlines():\n        if line.strip():\n            h, p = line.split(None, 1)\n            out[p.strip()] = h\n    return out\n\n\ndef record_names() -> list[str]:\n    return _read_bytes(\"RECORDS\").decode().split()\n\n\ndef verify(paths: list[str], sums: dict[str, str]) -> pd.DataFrame:\n    \"\"\"Read each file whole and compare its SHA-256 with the published list.\"\"\"\n    rows = []\n    for p in paths:\n        h = hashlib.sha256(_read_bytes(p)).hexdigest()\n        rows.append({\"file\": p, \"sha256\": h, \"matches\": h == sums.get(p)})\n    return pd.DataFrame(rows)\n\n\ndef _comments(header) -> dict[str, str]:\n    out = {}\n    for c in header.comments:\n        parts = re.split(r\"\\s+\", c.strip(), maxsplit=1)\n        if len(parts) == 2:\n            out[parts[0]] = parts[1].strip()\n    return out\n\n\ndef load_record(name: str) -> dict:\n    \"\"\"One record: raw and stored filtered signals (mV), header fields and intervals.\"\"\"\n    rec = wfdb.rdrecord(name, pn_dir=PN_DIR)\n    ann = wfdb.rdann(name, \"atr\", pn_dir=PN_DIR)\n    info = _comments(rec)\n    sig = pd.DataFrame(rec.p_signal, columns=rec.sig_name)\n    intervals = []\n    open_ = {}\n    for s, note in zip(ann.sample, ann.aux_note):\n        note = note.strip()\n        kind = {\"C\": \"contraction\", \"D\": \"dummy\"}[note[1]]\n        if note[0] == \"B\":\n            open_[kind] = int(s)\n        else:\n            intervals.append({\"record\": name, \"type\": kind, \"start\": open_.pop(kind),\n                              \"end\": int(s)})\n    assert not open_, f\"unclosed interval in {name}\"\n    rectype = info.get(\"RecType\")\n    return {\n        \"name\": name, \"signal\": sig, \"units\": rec.units, \"gain\": rec.adc_gain,\n        \"fs\": rec.fs, \"n\": rec.sig_len, \"rectype\": rectype,\n        \"gestation\": pd.to_numeric(info.get(\"Gestation\"), errors=\"coerce\"),\n        \"rectime\": pd.to_numeric(info.get(\"Rectime\"), errors=\"coerce\"),\n        \"intervals\": pd.DataFrame(intervals), \"header\": info,\n    }\n\n\n# ---------------------------------------------------------------- filtering and features\n\ndef bandpass(x: np.ndarray, band: tuple[float, float], order: int = FILTER_ORDER) -> np.ndarray:\n    sos = ss.butter(order, band, btype=\"band\", fs=FS, output=\"sos\")\n    return ss.sosfiltfilt(sos, x)\n\n\ndef sample_entropy(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = \"std\") -> float:\n    \"\"\"Sample entropy with Chebyshev distance and matches at distance <= r.\"\"\"\n    x = np.asarray(x, float)\n    tol = r * np.std(x) if r_mode == \"std\" else r\n    n = len(x)\n    counts = []\n    for mm in (m, m + 1):\n        emb = np.lib.stride_tricks.sliding_window_view(x, mm)[: n - m]\n        tree = cKDTree(emb)\n        c = tree.count_neighbors(tree, tol, p=np.inf)\n        counts.append((c - len(emb)) / 2)  # pairs i < j\n    b, a = counts\n    if a == 0 or b == 0:\n        return np.nan\n    return float(-np.log(a / b))\n\n\ndef spectrum(x: np.ndarray, nfft: str = \"n\") -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Normalized, smoothed power spectrum (frequencies in Hz, values from 0 to 1).\"\"\"\n    x = np.asarray(x, float)\n    n = len(x)\n    L = n if nfft == \"n\" else int(2 ** np.ceil(np.log2(n)))\n    X = np.fft.rfft(x * np.hanning(n), L)\n    P = np.abs(X) ** 2\n    f = np.arange(len(P)) * FS / L\n    w = max(1, int(round(SMOOTH_HZ / (FS / L))))\n    if w % 2 == 0:\n        w += 1\n    P = np.convolve(P, np.ones(w) / w, mode=\"same\")\n    return f, P / P.max()\n\n\ndef band_measures(f: np.ndarray, P: np.ndarray, band: tuple[float, float]) -> dict:\n    sel = (f >= band[0]) & (f <= band[1])\n    fb, pb = f[sel], P[sel]\n    c = np.cumsum(pb)\n    mf = fb[np.searchsorted(c, c[-1] / 2)]\n    return {\"MF\": float(mf), \"PA\": float(pb.max()), \"peak_f\": float(fb[np.argmax(pb)])}\n\n\ndef filtered_record(rec: dict, order: int = FILTER_ORDER) -> dict[str, dict[str, np.ndarray]]:\n    \"\"\"R0-3 and R0 to R3 of each signal, filtered over the whole record (M2).\"\"\"\n    out = {}\n    for s in SIGNALS:\n        x = rec[\"signal\"][RAW_CHANNEL[s]].to_numpy()\n        d = {\"R03\": bandpass(x, FULL_BAND, order)}\n        for b, edges in BANDS.items():\n            d[b] = bandpass(x, edges, order)\n        out[s] = d\n    return out\n\n\ndef interval_features(rec: dict, order: int = FILTER_ORDER, nfft: str = \"n\",\n                      r_modes=(\"std\", \"abs\"), stored_r03: bool = False) -> pd.DataFrame:\n    \"\"\"One row per interval and signal: SE (both O1 readings), MF, PA and peak frequency.\"\"\"\n    filt = filtered_record(rec, order)\n    rows = []\n    for _, iv in rec[\"intervals\"].iterrows():\n        a, e = iv[\"start\"], iv[\"end\"]\n        for s in SIGNALS:\n            row = {\"record\": rec[\"name\"], \"type\": iv[\"type\"], \"start\": a, \"end\": e, \"signal\": s}\n            r03 = (rec[\"signal\"][RAW_CHANNEL[s] + \"_Butter-4-bi-0.08-5\"].to_numpy()\n                   if stored_r03 else filt[s][\"R03\"])\n            f, P = spectrum(r03[a:e], nfft)\n            for b, edges in BANDS.items():\n                bm = band_measures(f, P, edges)\n                row[f\"MF_{b}\"] = bm[\"MF\"]\n                row[f\"PA_{b}\"] = bm[\"PA\"]\n                row[f\"peakf_{b}\"] = bm[\"peak_f\"]\n                for rm in r_modes:\n                    key = f\"SE_{b}\" if rm == \"std\" else f\"SEabs_{b}\"\n                    row[key] = sample_entropy(filt[s][b][a:e], r_mode=rm) if rm else np.nan\n            rows.append(row)\n    return pd.DataFrame(rows)\n\n\ndef record_table(records: list[dict], labor_rule: str = \"<3\") -> pd.DataFrame:\n    rows = []\n    for r in records:\n        if r[\"rectype\"] == \"Non-pregnant\":\n            group = \"non-pregnant\"\n        else:\n            gap = r[\"gestation\"] - r[\"rectime\"]\n            labor = gap < 3 if labor_rule == \"<3\" else gap <= 3\n            group = f\"{r['rectype'].lower()} {'labor' if labor else 'nonlabor'}\"\n        rows.append({\"record\": r[\"name\"], \"rectype\": r[\"rectype\"], \"rectime\": r[\"rectime\"],\n                     \"gestation\": r[\"gestation\"], \"group\": group})\n    return pd.DataFrame(rows)\n\n\ndef wide(feat: pd.DataFrame, signals: list[str], cols: list[str] = FEATURES) -> pd.DataFrame:\n    \"\"\"One row per interval, columns '<signal> <feature>'.\"\"\"\n    key = [\"record\", \"type\", \"start\", \"end\"]\n    parts = []\n    for s in signals:\n        d = feat[feat.signal == s].set_index(key)[cols]\n        d.columns = [f\"{s} {c}\" for c in cols]\n        parts.append(d)\n    return pd.concat(parts, axis=1).reset_index()\n\n\n# ---------------------------------------------------------------- statistics\n\ndef bhattacharyya(x1: np.ndarray, x2: np.ndarray) -> float:\n    m1, m2 = np.mean(x1), np.mean(x2)\n    v1, v2 = np.var(x1, ddof=1), np.var(x2, ddof=1)\n    return float((m1 - m2) ** 2 / (4 * (v1 + v2)) + 0.5 * np.log((v1 + v2) / (2 * np.sqrt(v1 * v2))))\n\n\ndef smote(X: np.ndarray, y: np.ndarray, seed: int, k: int = 5) -> tuple[np.ndarray, np.ndarray]:\n    from imblearn.over_sampling import SMOTE\n    return SMOTE(k_neighbors=k, random_state=seed).fit_resample(X, y)\n\n\nclass QDA:\n    def fit(self, X, y):\n        self.classes = np.unique(y)\n        self.params = []\n        n = len(y)\n        for c in self.classes:\n            Xc = X[y == c]\n            mu = Xc.mean(0)\n            S = np.atleast_2d(np.cov(Xc, rowvar=False))\n            S = S + np.eye(len(S)) * 1e-9 * max(np.trace(S) / len(S), 1e-300)\n            sign, logdet = np.linalg.slogdet(S)\n            self.params.append((mu, np.linalg.inv(S), logdet, np.log(len(Xc) / n)))\n        return self\n\n    def log_posterior(self, X):\n        L = []\n        for mu, Si, logdet, lp in self.params:\n            d = X - mu\n            L.append(lp - 0.5 * logdet - 0.5 * np.einsum(\"ij,jk,ik->i\", d, Si, d))\n        L = np.array(L).T\n        L -= L.max(1, keepdims=True)\n        P = np.exp(L)\n        return P / P.sum(1, keepdims=True)\n\n    def predict(self, X):\n        return self.classes[np.argmax(self.log_posterior(X), 1)]\n\n\ndef stratified_folds(y: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:\n    \"\"\"Fold index per sample, stratified by class.\"\"\"\n    fold = np.empty(len(y), int)\n    for c in np.unique(y):\n        idx = np.flatnonzero(y == c)\n        idx = idx[rng.permutation(len(idx))]\n        fold[idx] = np.arange(len(idx)) % k\n    return fold\n\n\ndef cv_qda(X: np.ndarray, y: np.ndarray, rng: np.random.Generator, k: int = 10,\n           reps: int = 30, positive=1) -> dict:\n    \"\"\"Repeated stratified k-fold QDA (M8). y in {0, 1}; `positive` is the class counted as\n    positive for Se and Sp (O6 a); O6 b swaps Se and Sp. AUC (O7): a, pooled out-of-fold\n    posteriors per repetition; b, mean of per-fold AUCs.\"\"\"\n    from sklearn.metrics import roc_auc_score\n    out = {\"Se\": [], \"Sp\": [], \"CA\": [], \"AUC_pooled\": [], \"AUC_fold\": []}\n    for _ in range(reps):\n        fold = stratified_folds(y, k, rng)\n        post = np.empty(len(y))\n        pred = np.empty(len(y))\n        fa = []\n        for f in range(k):\n            te = fold == f\n            q = QDA().fit(X[~te], y[~te])\n            p = q.log_posterior(X[te])[:, list(q.classes).index(positive)]\n            post[te] = p\n            pred[te] = q.predict(X[te])\n            if len(np.unique(y[te])) == 2:\n                fa.append(roc_auc_score(y[te] == positive, p))\n        tp = np.sum((pred == positive) & (y == positive))\n        tn = np.sum((pred != positive) & (y != positive))\n        out[\"Se\"].append(tp / np.sum(y == positive))\n        out[\"Sp\"].append(tn / np.sum(y != positive))\n        out[\"CA\"].append(np.mean(pred == y))\n        out[\"AUC_pooled\"].append(roc_auc_score(y == positive, post))\n        out[\"AUC_fold\"].append(np.mean(fa))\n    res = {m: 100 * float(np.mean(v)) for m, v in out.items()}\n    res[\"CA_sd\"] = 100 * float(np.std(out[\"CA\"]))\n    return res\n\n\ndef _cv_mce(X, y, fold, k):\n    err = 0\n    for f in range(k):\n        te = fold == f\n        q = QDA().fit(X[~te], y[~te])\n        err += np.sum(q.predict(X[te]) != y[te])\n    return err / len(y)\n\n\ndef sfs_aggregate(X: np.ndarray, y: np.ndarray, names: list[str], rng: np.random.Generator,\n                  runs: int = 200, holdout: float = 0.2, k: int = 10) -> dict:\n    \"\"\"Wrapper sequential forward selection with frequency-based aggregation (M9).\n\n    Methods, \"Assessing separability, feature selection, and feature ranking\", paragraphs 2 and\n    3: features presorted by descending Bhattacharyya criterion; in each of `runs` runs a\n    stratified 20% holdout is set aside, and on the training set SFS with QDA and the 10-fold\n    cross-validation misclassification error adds features one at a time over the entire set,\n    giving an MCE curve; the run's subset is its features up to the curve's minimum. The number\n    of final features is the minimum of the curve averaged over runs; the final features are the\n    most frequently selected ones, ranked by frequency (ties by Bhattacharyya order).\n    \"\"\"\n    order = np.argsort([-bhattacharyya(X[y == 1, j], X[y == 0, j]) for j in range(X.shape[1])],\n                       kind=\"stable\")\n    X = X[:, order]\n    names = [names[j] for j in order]\n    d = X.shape[1]\n    curves = np.empty((runs, d))\n    freq = np.zeros(d)\n    test_err = np.empty(runs)\n    for r in range(runs):\n        test = np.zeros(len(y), bool)\n        for c in np.unique(y):\n            idx = np.flatnonzero(y == c)\n            test[rng.choice(idx, int(round(holdout * len(idx))), replace=False)] = True\n        Xtr, ytr = X[~test], y[~test]\n        fold = stratified_folds(ytr, k, rng)\n        chosen, remaining = [], list(range(d))\n        for step in range(d):\n            errs = [_cv_mce(Xtr[:, chosen + [j]], ytr, fold, k) for j in remaining]\n            best = int(np.argmin(errs))\n            chosen.append(remaining.pop(best))\n            curves[r, step] = errs[best]\n        nbest = int(np.argmin(curves[r])) + 1\n        freq[chosen[:nbest]] += 1\n        q = QDA().fit(Xtr[:, chosen[:nbest]], ytr)\n        test_err[r] = np.mean(q.predict(X[test][:, chosen[:nbest]]) != y[test])\n    mean_curve = curves.mean(0)\n    n_final = int(np.argmin(mean_curve)) + 1\n    rank = np.argsort(-freq, kind=\"stable\")[:n_final]\n    return {\"n\": n_final, \"selected\": [names[j] for j in rank],\n            \"freq\": {names[j]: int(freq[j]) for j in np.argsort(-freq, kind=\"stable\")},\n            \"mean_curve\": mean_curve, \"test_mce\": float(test_err.mean())}\n"
}
```

```
File created successfully at: entries/jager-2018/tpehgt.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev1.py <<'EOF'
import sys, time, pickle; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd, resource
t=time.time()
names=T.record_names()
recs=[T.load_record(n) for n in names]
print('load',time.time()-t)
t=time.time()
f=T.interval_features(recs[10]); print('one record feats',time.time()-t, len(f))
pickle.dump(recs,open('recs.pkl','wb'))
print(f.head().T)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python dev1.py 2>&1 | tail -40
```

```
rec = wfdb.rdrecord(name, pn_dir=PN_DIR)
entries/jager-2018/tpehgt.py:130: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_t011.atr' as the path instead
  ann = wfdb.rdann(name, "atr", pn_dir=PN_DIR)
entries/jager-2018/tpehgt.py:129: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_t012' as the path instead
  rec = wfdb.rdrecord(name, pn_dir=PN_DIR)
entries/jager-2018/tpehgt.py:130: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_t012.atr' as the path instead
  ann = wfdb.rdann(name, "atr", pn_dir=PN_DIR)
entries/jager-2018/tpehgt.py:129: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_t013' as the path instead
  rec = wfdb.rdrecord(name, pn_dir=PN_DIR)
entries/jager-2018/tpehgt.py:130: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgt/1.0.0/tpehgt_t013.atr' as the path instead
  ann = wfdb.rdann(name, "atr", pn_dir=PN_DIR)
load 7.194204568862915
one record feats 1.2588214874267578 56
                    0            1            2            3            4
record    tpehgt_p006  tpehgt_p006  tpehgt_p006  tpehgt_p006  tpehgt_p006
type      contraction  contraction  contraction  contraction  contraction
start            1480         1480         1480         1480         4880
end              2570         2570         2570         2570         5980
signal             S1           S2           S3         TOCO           S1
MF_B0        0.366972     0.220183     0.293578     0.256881     0.236364
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev2.py <<'EOF'
import sys, time, pickle, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb'))
t=time.time()
feat=pd.concat([T.interval_features(r) for r in recs]); print('feats',time.time()-t)
v={}
for tag,kw in {'o2':dict(order=2),'pow2':dict(nfft='pow2'),'stored':dict(stored_r03=True)}.items():
    v[tag]=pd.concat([T.interval_features(r,r_modes=(),**kw) for r in recs])
print('variants',time.time()-t)
pickle.dump((feat,v),open('feat.pkl','wb'))
EOF
python dev2.py 2>&1 | grep -v Warn | tail
```

```
feats 47.62899708747864
variants 50.839420795440674
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev3.py <<'EOF'
import sys, pickle, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb')); feat,v=pickle.load(open('feat.pkl','rb'))
for rule in ('<3','<=3'):
    rt=T.record_table(recs,rule)
    iv=pd.concat([r['intervals'] for r in recs]).merge(rt,on='record')
    print(rule, iv.groupby(['group','type']).size().unstack())
rt=T.record_table(recs)
print(rt.groupby('rectype').size())
preg=rt[rt.rectype!='Non-pregnant']
print('rectime mean',preg.rectime.mean(), preg.rectime.std(), preg.groupby('rectype').gestation.agg(['mean','std']))
iv=pd.concat([r['intervals'] for r in recs]).merge(rt,on='record')
iv['len_s']=(iv.end-iv.start)/20
print(iv.groupby(['rectype','type']).len_s.agg(['count','mean','std']))
print(rt.assign(gap=rt.gestation-rt.rectime).to_string())
EOF
python dev3.py
```

```
<3 type              contraction  dummy
group                               
non-pregnant              NaN   53.0
preterm labor            12.0   12.0
preterm nonlabor         35.0   35.0
term labor                7.0    7.0
term nonlabor            46.0   46.0
<=3 type              contraction  dummy
group                               
non-pregnant              NaN   53.0
preterm labor            12.0   12.0
preterm nonlabor         35.0   35.0
term labor               12.0   12.0
term nonlabor            41.0   41.0
rectype
Non-pregnant     5
Preterm         13
Term            13
dtype: int64
rectime mean 30.192307692307693 2.757088765625521               mean       std
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev4.py <<'EOF'
import sys, pickle, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb')); feat,v=pickle.load(open('feat.pkl','rb'))
rt=T.record_table(recs,'<=3')
G=['preterm nonlabor','preterm labor','term nonlabor','term labor']
exp={'contraction':[[0.045,0.015,0.026,0.015],[0.054,0.024,0.050,0.025],[0.076,0.038,0.062,0.123],[0.060,0.039,0.065,0.013]],
 'dummy':[[0.144,0.024,0.065,0.015],[0.148,0.029,0.058,0.016],[0.251,0.096,0.132,0.084],[0.328,0.055,0.167,0.019]]}
for tag,F in [('main',feat)]+list(v.items()):
    F=F.merge(rt[['record','group']],on='record')
    for ty in ('contraction','dummy'):
        m=F[F.type==ty].groupby(['group','signal']).PA_B1.median().unstack().loc[G,T.SIGNALS]
        e=np.array(exp[ty]); ok=np.abs(m.values-e)<=0.1*e+1e-12
        print(tag,ty,'within',ok.sum()); print(m.round(3).to_string())
EOF
python dev4.py
```

```
main contraction within 4
signal               S1     S2     S3   TOCO
group                                       
preterm nonlabor  0.032  0.016  0.017  0.022
preterm labor     0.052  0.027  0.042  0.027
term nonlabor     0.051  0.029  0.049  0.103
term labor        0.046  0.022  0.032  0.013
main dummy within 5
signal               S1     S2     S3   TOCO
group                                       
preterm nonlabor  0.132  0.024  0.055  0.012
preterm labor     0.182  0.024  0.060  0.021
term nonlabor     0.289  0.085  0.208  0.086
term labor        0.581  0.050  0.214  0.017
o2 contraction within 5
signal               S1     S2     S3   TOCO
group                                       
preterm nonlabor  0.035  0.018  0.020  0.023
preterm labor     0.057  0.028  0.047  0.030
term nonlabor     0.055  0.033  0.056  0.112
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev5.py <<'EOF'
import sys, pickle, warnings, zlib; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd, scipy.stats as st
recs=pickle.load(open('recs.pkl','rb')); feat,v=pickle.load(open('feat.pkl','rb'))
rt=T.record_table(recs,'<=3')
F=feat.merge(rt[['record','group','rectype']],on='record')
# fig7
tn=F[(F.group=='term nonlabor')&(F.type=='contraction')&F.signal.isin(['S2','S3','TOCO'])]
pf=tn.peakf_B1
print('fig7 n',len(pf),'p10-90',np.percentile(pf,[10,90]),'minmax',pf.min(),pf.max())
for s,g in tn.groupby('signal'): print(s,np.percentile(g.peakf_B1,[10,50,90]).round(3), g.peakf_B1.min(),g.peakf_B1.max())
# harmonics
H=F[(F.group=='term nonlabor')&F.signal.isin(['S2','S3'])]
tot=0;ok=0
for (s,ty),g in H.groupby(['signal','type']):
    g=g[g.PA_B1>=g.PA_B1.median()]
    m=(abs(g.peakf_B2-2*g.peakf_B1)<=0.1)&(abs(g.peakf_B3-3*g.peakf_B1)<=0.1)
    print('harm',s,ty,len(g),m.mean(), (abs(g.peakf_B2-2*g.peakf_B1)<=0.1).mean())
    tot+=len(g); ok+=m.sum()
print('harm all',ok,tot,ok/tot)
# fig16
for col in ('SE_B1','SEabs_B1'):
    Fg=F.copy(); Fg['g']=np.where(Fg.rectype=='Non-pregnant','non-pregnant dummy',Fg.rectype.str.lower()+' '+Fg.type)
    print(Fg.groupby(['g','signal'])[col].median().unstack().round(3))
# fig15 nonpregnant
Fg['g2']=np.where(Fg.rectype=='Non-pregnant','np',Fg.rectype.str.lower())
print(Fg.groupby(['g2','type','signal']).PA_B1.median().unstack().round(3))
# t-test and bhatt SMOTE
for ty in ('contraction','dummy'):
    d=F[(F.type==ty)&(F.rectype!='Non-pregnant')]
    W=T.wide(d,T.SIGNALS,['PA_B1']).merge(rt[['record','rectype']],on='record')
    X=W[[f'{s} PA_B1' for s in T.SIGNALS]].values; y=(W.rectype=='Preterm').values.astype(int)
    for off in (0,1000,2000):
        Xb,yb=T.smote(X,y,zlib.crc32(b'jager-2018/term-above-preterm-pa-b1')+off)
        out=[]
        for j,s in enumerate(T.SIGNALS):
            a,b=Xb[yb==0,j],Xb[yb==1,j]
            tt=st.ttest_ind(a,b); out.append((s,round(a.mean()/b.mean(),2),'%.1e'%tt.pvalue, round(T.bhattacharyya(a,b),3)))
        print(ty,off,len(yb),out)
EOF
python dev5.py
```

```
fig7 n 123 p10-90 [1.01441365 1.43920596] minmax 1.0004589261128958 1.8714285714285714
S2 [1.006 1.302 1.489] 1.0004589261128958 1.8714285714285714
S3 [1.035 1.287 1.427] 1.0004589261128958 1.5234102026554857
TOCO [1.037 1.322 1.406] 1.0062893081761006 1.5067079463364292
harm S2 contraction 21 0.3333333333333333 0.6190476190476191
harm S2 dummy 21 0.47619047619047616 0.7142857142857143
harm S3 contraction 21 0.7142857142857143 0.8571428571428571
harm S3 dummy 21 0.5714285714285714 0.7142857142857143
harm all 44 84 0.5238095238095238
signal                  S1     S2     S3   TOCO
g                                              
non-pregnant dummy   0.453  0.460  0.498  0.689
preterm contraction  0.483  0.554  0.512  0.506
preterm dummy        0.440  0.555  0.474  0.568
term contraction     0.480  0.530  0.477  0.445
term dummy           0.399  0.525  0.447  0.561
signal                S1   S2   S3  TOCO
g                                       
non-pregnant dummy  -0.0 -0.0 -0.0  -0.0
preterm contraction -0.0 -0.0 -0.0  -0.0
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && cat > dev6.py <<'EOF'
import sys, pickle, warnings, zlib, time; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd, scipy.stats as st
recs=pickle.load(open('recs.pkl','rb')); feat,v=pickle.load(open('feat.pkl','rb'))
rt=T.record_table(recs,'<=3')
F=feat.merge(rt[['record','group','rectype']],on='record')
def task(ty, sigs, pos_groups, neg_groups, feats=T.FEATURES):
    W=T.wide(F[F.type==ty] if ty!='np' else F, sigs, feats).merge(rt[['record','group']],on='record')
    W=W[W.group.isin(pos_groups+neg_groups)]
    cols=[f'{s} {c}' for s in sigs for c in feats]
    return W[cols].values, W.group.isin(pos_groups).values.astype(int), cols
seed=zlib.crc32(b'jager-2018/table3-pa-b1-classification')
for name,pg,ng in [('nonlabor',['preterm nonlabor'],['term nonlabor']),('all',['preterm nonlabor','preterm labor'],['term nonlabor','term labor'])]:
  for ty in ('contraction','dummy'):
    for sigs in (['S2'],['TOCO'],['S2','TOCO']):
        X,y,c=task(ty,sigs,pg,ng,['PA_B1'])
        Xb,yb=T.smote(X,y,seed)
        r=T.cv_qda(Xb,yb,np.random.default_rng(seed+1))
        print(name,ty,sigs,np.bincount(y),np.bincount(yb),{k:round(v,2) for k,v in r.items()})
# time one SFS
X,y,c=task('contraction',['S2','S3'],['preterm nonlabor','preterm labor'],['term nonlabor','term labor'])
Xb,yb=T.smote(X,y,seed)
t=time.time(); r=T.sfs_aggregate(Xb,yb,c,np.random.default_rng(1),runs=5); print('5 runs',time.time()-t, r['n'], r['selected'])
EOF
python dev6.py
```

```
Thu Dec  3 02:13:52 UTC 2026
nonlabor contraction ['S2'] [41 35] [41 41] {'Se': 89.92, 'Sp': 29.27, 'CA': 59.59, 'AUC_pooled': 61.01, 'AUC_fold': 62.72, 'CA_sd': 0.41}
nonlabor contraction ['TOCO'] [41 35] [41 41] {'Se': 96.5, 'Sp': 39.67, 'CA': 68.09, 'AUC_pooled': 73.38, 'AUC_fold': 75.76, 'CA_sd': 0.95}
nonlabor contraction ['S2', 'TOCO'] [41 35] [41 41] {'Se': 92.28, 'Sp': 39.27, 'CA': 65.77, 'AUC_pooled': 68.82, 'AUC_fold': 71.07, 'CA_sd': 0.94}
nonlabor dummy ['S2'] [41 35] [41 41] {'Se': 92.68, 'Sp': 47.24, 'CA': 69.96, 'AUC_pooled': 77.22, 'AUC_fold': 78.3, 'CA_sd': 0.67}
nonlabor dummy ['TOCO'] [41 35] [41 41] {'Se': 95.69, 'Sp': 51.3, 'CA': 73.5, 'AUC_pooled': 74.72, 'AUC_fold': 77.44, 'CA_sd': 0.89}
nonlabor dummy ['S2', 'TOCO'] [41 35] [41 41] {'Se': 93.58, 'Sp': 63.41, 'CA': 78.5, 'AUC_pooled': 79.43, 'AUC_fold': 80.17, 'CA_sd': 0.92}
all contraction ['S2'] [53 47] [53 53] {'Se': 92.39, 'Sp': 29.18, 'CA': 60.79, 'AUC_pooled': 48.36, 'AUC_fold': 47.94, 'CA_sd': 0.53}
all contraction ['TOCO'] [53 47] [53 53] {'Se': 94.34, 'Sp': 33.08, 'CA': 63.71, 'AUC_pooled': 70.72, 'AUC_fold': 72.7, 'CA_sd': 0.53}
all contraction ['S2', 'TOCO'] [53 47] [53 53] {'Se': 94.15, 'Sp': 34.28, 'CA': 64.21, 'AUC_pooled': 62.91, 'AUC_fold': 64.42, 'CA_sd': 0.48}
all dummy ['S2'] [53 47] [53 53] {'Se': 96.1, 'Sp': 39.87, 'CA': 67.99, 'AUC_pooled': 72.59, 'AUC_fold': 72.85, 'CA_sd': 0.54}
all dummy ['TOCO'] [53 47] [53 53] {'Se': 95.47, 'Sp': 41.57, 'CA': 68.52, 'AUC_pooled': 70.23, 'AUC_fold': 72.95, 'CA_sd': 0.57}
all dummy ['S2', 'TOCO'] [53 47] [53 53] {'Se': 95.79, 'Sp': 48.81, 'CA': 72.3, 'AUC_pooled': 75.61, 'AUC_fold': 77.15, 'CA_sd': 0.86}
5 runs 2.075798749923706 13 ['S3 PA_B3', 'S3 MF_B2', 'S2 SE_B1', 'S3 SE_B1', 'S3 MF_B1', 'S2 PA_B3', 'S2 MF_B0', 'S2 MF_B2', 'S3 SE_B2', 'S3 SE_B0', 'S3 MF_B0', 'S2 MF_B3', 'S2 SE_B2']
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/jager-2018/tpehgt.py",
 "old_string": "def _cv_mce(X, y, fold, k):\n    err = 0\n    for f in range(k):\n        te = fold == f\n        q = QDA().fit(X[~te], y[~te])\n        err += np.sum(q.predict(X[te]) != y[te])\n    return err / len(y)",
 "new_string": "class _FoldStats:\n    \"\"\"Per fold and class sums of the training data, so that the cross-validated QDA error of\n    any feature subset is computed in one batch (the same model as `QDA`).\"\"\"\n\n    def __init__(self, X, y, fold, k):\n        self.X, self.y, self.fold = X, y, fold\n        self.classes = np.unique(y)\n        n_c = np.array([[np.sum((fold != f) & (y == c)) for c in self.classes] for f in range(k)])\n        s1 = np.array([[X[(fold != f) & (y == c)].sum(0) for c in self.classes] for f in range(k)])\n        s2 = np.array([[X[(fold != f) & (y == c)].T @ X[(fold != f) & (y == c)]\n                        for c in self.classes] for f in range(k)])\n        self.n_c, self.s1, self.s2 = n_c, s1, s2\n        self.logprior = np.log(n_c / n_c.sum(1, keepdims=True))\n\n    def mce(self, idx: list[int]) -> float:\n        idx = np.asarray(idx)\n        n = self.n_c[..., None].astype(float)\n        mu = self.s1[..., idx] / n\n        S = (self.s2[..., idx[:, None], idx[None, :]] - n[..., None] * mu[..., :, None] * mu[..., None, :])\n        S /= (n[..., None] - 1)\n        s = len(idx)\n        tr = np.trace(S, axis1=-2, axis2=-1) / s\n        S = S + np.eye(s) * (1e-9 * np.maximum(tr, 1e-300))[..., None, None]\n        Si = np.linalg.inv(S)\n        _, logdet = np.linalg.slogdet(S)\n        x = self.X[:, idx]\n        f = self.fold\n        d = x[:, None, :] - mu[f]                       # (n, classes, s)\n        q = np.einsum(\"ncs,ncst,nct->nc\", d, Si[f], d)\n        score = self.logprior[f] - 0.5 * logdet[f] - 0.5 * q\n        pred = self.classes[np.argmax(score, 1)]\n        return float(np.mean(pred != self.y))"
}
```

```
The file entries/jager-2018/tpehgt.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/jager-2018/tpehgt.py",
 "old_string": "        fold = stratified_folds(ytr, k, rng)\n        chosen, remaining = [], list(range(d))\n        for step in range(d):\n            errs = [_cv_mce(Xtr[:, chosen + [j]], ytr, fold, k) for j in remaining]",
 "new_string": "        fs = _FoldStats(Xtr, ytr, stratified_folds(ytr, k, rng), k)\n        chosen, remaining = [], list(range(d))\n        for step in range(d):\n            errs = [fs.mce(chosen + [j]) for j in remaining]"
}
```

```
The file entries/jager-2018/tpehgt.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,time; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np
rng=np.random.default_rng(0)
X=rng.normal(size=(90,8)); y=(rng.random(90)<0.5).astype(int); X[y==1]+=0.5; X[y==1,0]*=2
fold=T.stratified_folds(y,10,rng)
fs=T._FoldStats(X,y,fold,10)
for idx in ([0],[1,3],[0,2,5,7],list(range(8))):
    err=0
    for f in range(10):
        te=fold==f; q=T.QDA().fit(X[~te],y[~te]); err+=np.sum(q.predict(X[te])!=y[te])
    print(idx, err/90, fs.mce(idx))
t=time.time(); r=T.sfs_aggregate(np.hstack([X,X+rng.normal(size=X.shape)]),y,[str(i) for i in range(16)],rng,runs=20); print(time.time()-t, r['n'], r['selected'])
EOF
```

```
[0] 0.16666666666666666 0.3
[1, 3] 0.16666666666666666 0.3888888888888889
[0, 2, 5, 7] 0.16666666666666666 0.24444444444444444
[0, 1, 2, 3, 4, 5, 6, 7] 0.16666666666666666 0.16666666666666666
0.3371124267578125 6 ['0', '7', '1', '4', '8', '6']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,time; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np
rng=np.random.default_rng(0)
X=rng.normal(size=(90,8)); y=(rng.random(90)<0.5).astype(int); X[y==1]+=0.5; X[y==1,0]*=2
fold=T.stratified_folds(y,10,rng)
fs=T._FoldStats(X,y,fold,10)
for idx in ([0],[1,3],[0,2,5,7],list(range(8))):
    err=0
    for f in range(10):
        te=fold==f; Xs=X[:,idx]; q=T.QDA().fit(Xs[~te],y[~te]); err+=np.sum(q.predict(Xs[te])!=y[te])
    print(idx, err/90, fs.mce(idx))
EOF
```

```
[0] 0.3 0.3
[1, 3] 0.3888888888888889 0.3888888888888889
[0, 2, 5, 7] 0.24444444444444444 0.24444444444444444
[0, 1, 2, 3, 4, 5, 6, 7] 0.16666666666666666 0.16666666666666666
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i 's/runs=5); print/runs=200); print/' dev6.py && python dev6.py 2>&1 | tail -1
```

```
5 runs 8.146787881851196 11 ['S3 MF_B2', 'S3 SE_B1', 'S2 MF_B2', 'S2 SE_B1', 'S3 MF_B0', 'S3 PA_B3', 'S3 SE_B0', 'S3 MF_B3', 'S3 PA_B2', 'S3 SE_B2', 'S2 MF_B0']
Shell cwd was reset to
```

**Agent**

Descriptive measures and the classification machinery work (a vectorised QDA makes the 200-run selection about 8 s per task). Now assembling the notebook.

**Agent calls Bash**

```bash
date -u; grep -n "^name\|^notebooks\|tags\|finding" tools/entry.py | head -40; ls schemas;
```

```
Thu Dec  3 02:15:20 UTC 2026
236:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
281:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
288:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
289:                numbers = [f.get("finding") for f in rec.get("findings") or []]
291:                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
293:                for f in rec.get("findings") or []:
296:                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
299:                        report.error(where, f"reconciliation: finding {now} is not in this record")
306:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
309:                                    "list the source under `inputs` and record the missing names as a finding "
325:        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
326:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
333:        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
352:        for n, f in enumerate(attempt.get("findings") or [], 1):
354:                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
358:                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
360:            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
363:                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
367:                    report.error(where, f"finding {n}: {d} is not a dataset of this attemp
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:4]+nb.cells[-2:]:
    print(c.cell_type, c.metadata.get('tags'), c.source[:1500]); print('----')
print([c.metadata.get('tags') for c in nb.cells])
EOF
```

```
markdown None # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
analysis notebook `Fig1-S1.ipynb` (GitLab `ean26/danionella_omr_neuralcircuits2025`, commit
[... 79 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb.py",
 "content": "import json, sys\nimport nbformat\nfrom nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook\n\nRESULTS = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}\ncells = []\n\n\ndef md(s, tags=None):\n    c = new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef result(cid):\n    md(RESULTS.get(cid, \"**Result: pending.**\"))\n\n\ndef section(cid, quote):\n    md(f\"## {cid}\\n\\n> {quote}\")\n\n\nmd(open(\"/tmp/claude/header.md\").read())\n\ncode('''\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nimport scipy.signal as ss\nfrom scipy import stats\n\nimport tpehgt as T\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\n\nPAPER = \"jager-2018\"\n\n\ndef seed_of(claim, offset=0):\n    \"\"\"The claim's seed (docs/protocol.md, Write the entry); offsets 1000 to 4000 for the spread.\"\"\"\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode()) + offset\n\n\nOFFSETS = [0, 1000, 2000, 3000, 4000]\nstarted = time.time()\nsums = T.checksums()\nnames = T.record_names()\nrecs = [T.load_record(n) for n in names]\nprint(f\"{len(recs)} records of PhysioNet {T.SLUG} {T.VERSION} read in {time.time() - started:.0f} s\")\n''')\n\nmd('''\n## Data check\n\nEvery file read is checked against the version's SHA256SUMS.txt (whose own SHA-256 is checked\nagainst the registry's target list). The PDF of the paper deposited with the data is not read.\n''')\n\ncode('''\npaths = [\"RECORDS\", \"ANNOTATORS\"] + [f\"{n}.{e}\" for n in names for e in (\"hea\", \"dat\", \"atr\")]\ncheck = T.verify(paths, sums)\nprint(f\"{check.matches.sum()} of {len(check)} files match SHA256SUMS.txt; files in the list:\", len(sums))\nprint(\"not read:\", sorted(set(sums) - set(paths)))\nprint(check.to_string(index=False))\n''', [\"sanity\"])\n\ncode('''\ninfo = pd.DataFrame([{\n    \"record\": r[\"name\"], \"type\": r[\"rectype\"], \"fs\": r[\"fs\"], \"samples\": r[\"n\"],\n    \"minutes\": round(r[\"n\"] / r[\"fs\"] / 60, 2), \"gain\": r[\"gain\"][0], \"units\": r[\"units\"][0],\n    \"rectime\": r[\"rectime\"], \"gestation\": r[\"gestation\"],\n    \"contractions\": int((r[\"intervals\"].type == \"contraction\").sum()) if len(r[\"intervals\"]) else 0,\n    \"dummies\": int((r[\"intervals\"].type == \"dummy\").sum()) if len(r[\"intervals\"]) else 0}\n    for r in recs])\nprint(\"Records per type:\", info.type.value_counts().to_dict())\nprint(\"Channels:\", list(recs[0][\"signal\"].columns))\nprint(\"Sampling rates:\", info.fs.unique().tolist(), \"Hz; record lengths\",\n      info.minutes.min(), \"to\", info.minutes.max(), \"min\")\nprint(\"Gains (digital units per mV) by type:\", info.groupby(\"type\").gain.unique().to_dict())\nprint(info.to_string(index=False))\nrng_tab = pd.DataFrame({ch: pd.concat([r[\"signal\"][ch] for r in recs]).describe(percentiles=[0.01, 0.99])\n                        for ch in recs[0][\"signal\"].columns}).T\nprint(\"\\\\nValues of every channel over all records (mV):\")\nprint(rng_tab.round(4).to_string())\n''', [\"sanity\"])\n\nmd('''\nThe paper states 20 Hz sampling, 30-min records, 26 records of pregnant women (13 preterm, 13\nterm) and 5 of non-pregnant women; the headers agree. The header field `Gestation` is the week of\ndelivery and `Rectime` the week of recording: the paper gives tpehgt_p006 as recorded in the 26th\nweek with delivery in the 36th, tpehgt_t011 in the 29th and 39th, and tpehgt_p008 in the 26th and\n32nd, and the headers give the same (table above). The units are mV for all channels; the\nnon-pregnant records are stored with a different gain (13107 against 819 per mV) and their\nsignals have amplitudes of the same order, which is consistent with a correct gain for both.\n''')\n\ncode('''\n# The depositors' filtered channels (\"_Butter-4-bi-0.08-5\") against our filter of the raw channel\n# (M2), for both readings of the filter order (O2), away from the first and last 200 s.\nrows = []\nfor r in recs:\n    m = slice(4000, r[\"n\"] - 4000)\n    for s, ch in T.RAW_CHANNEL.items():\n        x, stored = r[\"signal\"][ch].to_numpy(), r[\"signal\"][ch + \"_Butter-4-bi-0.08-5\"].to_numpy()\n        for order in (4, 2):\n            y = T.bandpass(x, T.FULL_BAND, order)\n            rows.append({\"record\": r[\"name\"], \"signal\": s, \"order\": order,\n                         \"r\": np.corrcoef(y[m], stored[m])[0, 1],\n                         \"sd_ratio\": np.std(y[m]) / np.std(stored[m])})\nfc = pd.DataFrame(rows)\nprint(\"Correlation of our filtered signal with the stored one, by design order:\")\nprint(fc.groupby(\"order\")[[\"r\", \"sd_ratio\"]].describe(percentiles=[0.5]).round(4).to_string())\nprint(\"Records and signals where order 4 fits better (higher r):\",\n      int((fc[fc.order == 4].r.to_numpy() > fc[fc.order == 2].r.to_numpy()).sum()), \"of\", len(fc) // 2)\nedge = []\nfor r in recs:\n    x, stored = r[\"signal\"][\"EHG2\"].to_numpy(), r[\"signal\"][\"EHG2_Butter-4-bi-0.08-5\"].to_numpy()\n    y = T.bandpass(x, T.FULL_BAND, 4)\n    edge.append([np.corrcoef(y[a:a + 1200], stored[a:a + 1200])[0, 1] for a in (0, 18000, r[\"n\"] - 1200)])\nedge = np.array(edge)\nprint(\"\\\\nS2, correlation in the first, a middle and the last minute (median over records):\",\n      np.round(np.median(edge, 0), 4))\n''', [\"sanity\"])\n\nmd('''\nThe stored filtered channels agree with a zero-phase Butterworth band-pass of design order 4 from\n0.08 to 5 Hz (four poles per band edge, reading O2 a) better than with order 2, away from the\nrecord edges. In the first and last minute they agree less, which is consistent with the\ndepositors having filtered longer recordings than the 30 min deposited; no interval analysed here\ndepends on it, since our own filter of the raw channels is used (M2) and the stored channel is a\nvariant for Table 1.\n''')\n\ncode('''\n# Do the annotations share the clock of the signals? Contraction intervals were set on deflections\n# of the TOCO signal (Methods, TPEHGT DS, paragraph 2). The contrast in TOCO level (contraction\n# minus dummy, each relative to the record's median) should be largest at zero shift and fall when\n# the annotations are shifted in time.\ndef toco_contrast(shift_s):\n    vals = {\"contraction\": [], \"dummy\": []}\n    for r in recs:\n        if r[\"rectype\"] == \"Non-pregnant\":\n            continue\n        toco = r[\"signal\"][\"TOCO\"].to_numpy()\n        base = np.median(toco)\n        for _, iv in r[\"intervals\"].iterrows():\n            a, e = iv.start + int(shift_s * 20), iv.end + int(shift_s * 20)\n            if a < 0 or e > len(toco):\n                continue\n            vals[iv.type].append(np.mean(toco[a:e]) - base)\n    return np.mean(vals[\"contraction\"]) - np.mean(vals[\"dummy\"])\n\nshifts = [-300, -120, -60, -30, 0, 30, 60, 120, 300]\ncontrast = pd.Series([toco_contrast(s) for s in shifts], index=shifts, name=\"TOCO contraction - dummy (mV)\")\nprint(contrast.round(4).to_string())\n''', [\"sanity\"])\n\nmd('''\nThe TOCO contrast between contraction and dummy intervals is largest with the annotations as they\nare and falls when they are shifted by 30 s or more, so the annotations share the clock of the\nsignals.\n''')\n\ncode('''\n# Recordings deposited twice: correlation of every pair of records, per filtered signal, over\n# samples 2000 to 30000.\nmx = []\nfor i in range(len(recs)):\n    for j in range(i + 1, len(recs)):\n        for ch in (\"EHG1\", \"EHG2\", \"EHG3\", \"TOCO\"):\n            a = recs[i][\"signal\"][ch + \"_Butter-4-bi-0.08-5\"].to_numpy()[2000:30000]\n            b = recs[j][\"signal\"][ch + \"_Butter-4-bi-0.08-5\"].to_numpy()[2000:30000]\n            mx.append((abs(np.corrcoef(a, b)[0, 1]), recs[i][\"name\"], recs[j][\"name\"], ch))\nmx.sort(reverse=True)\nprint(\"Largest absolute correlations between records:\", [(round(c, 3), a, b, ch) for c, a, b, ch in mx[:3]])\n''', [\"sanity\"])\n\nmd('''\nNo two records share a signal (the largest correlation between any two records is printed above),\nso each record is counted once.\n''')\n\nmd('''\n### Finding: the non-pregnant records reuse the interval positions of term records\n\nThe paper says the non-pregnant dummy intervals were set to lengths like those of annotated\ncontraction intervals. In the files, each non-pregnant record's interval boundaries are those of\none term record.\n''')\n\ncode('''\ndef bounds(r):\n    iv = r[\"intervals\"]\n    return set(iv.start) | set(iv.end)\n\nfor n in [r for r in recs if r[\"rectype\"] == \"Non-pregnant\"]:\n    best = max((r for r in recs if r[\"rectype\"] == \"Term\"), key=lambda t: len(bounds(n) & bounds(t)))\n    shared = len(bounds(n) & bounds(best))\n    print(f\"{n['name']}: {len(n['intervals'])} intervals, {len(bounds(n))} boundaries; \"\n          f\"{shared} are boundaries of {best['name']} ({len(best['intervals'])} intervals), \"\n          f\"identical intervals: {len(n['intervals'].merge(best['intervals'], on=['start', 'end']))}\")\n''', [\"finding-nonpregnant-intervals-copied\"])\n\nmd('''\nAll five non-pregnant records carry interval boundaries at the same samples as a term record\n(tpehgt_n001 those of tpehgt_t002, and so on), contraction and dummy intervals of the term record\nalike, all marked as dummy. Nothing in the files or the paper says that the positions were copied;\nit bears on the paper's statement that the non-pregnant dummy intervals were annotated, and on\ntheir mean length (claim tpehgt-composition).\n''')\n\nmd('''\n## Features\n\nEach signal of each record is filtered over the whole record (M2): 0.08 to 5 Hz (R0-3) and one\nfilter per band (R0 to R3). For every interval and signal: sample entropy of R0 to R3 under both\nreadings of the tolerance (O1), and from the spectrum of R0-3 the median frequency, the peak\namplitude and the frequency of the peak in each band (M4). The variants of Table 1 repeat the\nspectral measures with a filter of order 2 (O2 b), zero padding to a power of two (O3), and the\ndepositors' stored filtered channel.\n''')\n\ncode('''\nt0 = time.time()\nfeat = pd.concat([T.interval_features(r) for r in recs], ignore_index=True)\nvariants = {\n    \"order 2 (O2 b)\": pd.concat([T.interval_features(r, order=2, r_modes=()) for r in recs]),\n    \"FFT padded to 2^k (O3)\": pd.concat([T.interval_features(r, nfft=\"pow2\", r_modes=()) for r in recs]),\n    \"stored filtered channel\": pd.concat([T.interval_features(r, stored_r03=True, r_modes=()) for r in recs]),\n}\ngroups3 = T.record_table(recs, \"<3\")\ngroups = T.record_table(recs, \"<=3\")\nfeat = feat.merge(groups[[\"record\", \"rectype\", \"group\"]], on=\"record\")\nvariants = {k: v.merge(groups[[\"record\", \"rectype\", \"group\"]], on=\"record\") for k, v in variants.items()}\nprint(f\"features of {feat.groupby(['record', 'start']).ngroups} intervals x {feat.signal.nunique()} signals \"\n      f\"in {time.time() - t0:.0f} s\")\nprint(\"missing values per column:\", feat.isna().sum()[feat.isna().sum() > 0].to_dict())\nprint(feat.describe().T[[\"min\", \"50%\", \"max\"]].round(4).to_string())\n''')\n\nmd('''\nWith r = 0.15 in the signal's units (O1 b, mV) every template matches every other, since the\nband-limited signals are far smaller than 0.15 mV, and the sample entropy is 0 for every interval\n(`SEabs_*` above). That reading carries no information, so the sample entropies below use O1 a,\n0.15 times the standard deviation of the segment; this is recorded as an assumption.\n''')\n\nGROUPS = '[\"preterm nonlabor\", \"preterm labor\", \"term nonlabor\", \"term labor\"]'\n\n# -------------------------------------------------------------------------------- composition\nsection(\"tpehgt-composition\", \"The TPEHGT DS holds 26 records of pregnant women (13 preterm, 13 term) and 5 of \"\n        \"non-pregnant women, with 47 contraction and 47 dummy intervals in preterm records, 53 and 53 in term \"\n        \"records and 53 dummy intervals in non-pregnant records; mean recording week 30.2, mean delivery week \"\n        \"33.7 (preterm) and 38.1 (term); mean interval lengths of 82 to 92 s.\")\ncode('''\niv = pd.concat([r[\"intervals\"] for r in recs]).merge(groups[[\"record\", \"rectype\"]], on=\"record\")\niv[\"length_s\"] = (iv.end - iv.start) / 20\npreg = groups[groups.rectype != \"Non-pregnant\"]\ncomp = [\n    (\"preterm records\", (groups.rectype == \"Preterm\").sum(), 13, 0),\n    (\"term records\", (groups.rectype == \"Term\").sum(), 13, 0),\n    (\"non-pregnant records\", (groups.rectype == \"Non-pregnant\").sum(), 5, 0),\n    (\"preterm contraction intervals\", ((iv.rectype == \"Preterm\") & (iv.type == \"contraction\")).sum(), 47, 0),\n    (\"preterm dummy intervals\", ((iv.rectype == \"Preterm\") & (iv.type == \"dummy\")).sum(), 47, 0),\n    (\"term contraction intervals\", ((iv.rectype == \"Term\") & (iv.type == \"contraction\")).sum(), 53, 0),\n    (\"term dummy intervals\", ((iv.rectype == \"Term\") & (iv.type == \"dummy\")).sum(), 53, 0),\n    (\"non-pregnant dummy intervals\", ((iv.rectype == \"Non-pregnant\") & (iv.type == \"dummy\")).sum(), 53, 0),\n    (\"mean recording week, pregnant records\", preg.rectime.mean(), 30.2, 2.76),\n    (\"mean delivery week, preterm records\", preg[preg.rectype == \"Preterm\"].gestation.mean(), 33.7, 1.97),\n    (\"mean delivery week, term records\", preg[preg.rectype == \"Term\"].gestation.mean(), 38.1, 1.04),\n]\nfor rt, ty, e in [(\"Preterm\", \"contraction\", 82), (\"Term\", \"contraction\", 88), (\"Preterm\", \"dummy\", 83),\n                  (\"Term\", \"dummy\", 89), (\"Non-pregnant\", \"dummy\", 92)]:\n    comp.append((f\"mean length, {rt.lower()} {ty} intervals (s)\",\n                 iv[(iv.rectype == rt) & (iv.type == ty)].length_s.mean(), e, 0.1 * e))\ncomp = pd.DataFrame(comp, columns=[\"quantity\", \"measured\", \"expected\", \"tolerance\"])\ncomp[\"holds\"] = (comp.measured - comp.expected).abs() <= comp.tolerance + 1e-9\nprint(comp.round(3).to_string(index=False))\nprint(\"\\\\nholds:\", comp.holds.sum(), \"of\", len(comp))\nprint(\"SD of recording week\", round(preg.rectime.std(), 2), \"(paper 2.76); SD of delivery week, preterm\",\n      round(preg[preg.rectype == \"Preterm\"].gestation.std(), 2), \"(1.97), term\",\n      round(preg[preg.rectype == \"Term\"].gestation.std(), 2), \"(1.04)\")\nprint(\"Interval lengths, mean and SD (s):\")\nprint(iv.groupby([\"rectype\", \"type\"]).length_s.agg([\"count\", \"mean\", \"std\", \"min\", \"max\"]).round(1).to_string())\n''', [\"claim:tpehgt-composition\"])\nresult(\"tpehgt-composition\")\n\n# -------------------------------------------------------------------------------- labor split\nsection(\"labor-split-counts\", \"With a boundary of three weeks between recording and delivery, the intervals \"\n        \"of each type split into 35 preterm nonlabor, 12 preterm labor, 41 term nonlabor and 12 term labor.\")\ncode('''\nfor rule, tab in [(\"delivery less than 3 weeks after recording\", groups3),\n                  (\"delivery at most 3 weeks after recording\", groups)]:\n    c = (pd.concat([r[\"intervals\"] for r in recs]).merge(tab, on=\"record\")\n         .groupby([\"group\", \"type\"]).size().unstack())\n    print(rule)\n    print(c.to_string(), \"\\\\n\")\nprint(\"Records per group (at most 3 weeks):\", groups.groupby(\"group\").record.apply(list).to_dict())\n''', [\"claim:labor-split-counts\"])\nresult(\"labor-split-counts\")\nmd('''\nThe groups below use the reading that gives the paper's counts, delivery at most three weeks\nafter recording (O4).\n''')\n\n# -------------------------------------------------------------------------------- fig5-6\nsection(\"fig5-6-example-spectrograms\", \"In a preterm nonlabor record (tpehgt_p006) and a term nonlabor record \"\n        \"(tpehgt_t011), both ten weeks from delivery, maternal heart activity above 1.0 Hz is stronger in the EHG \"\n        \"signal S3 of the term record, and present in the TOCO signal of the term record but absent in that of \"\n        \"the preterm record.\")\ncode('''\nbyname = {r[\"name\"]: r for r in recs}\nrows = []\nfor name in (\"tpehgt_p006\", \"tpehgt_t011\"):\n    for s in (\"S3\", \"TOCO\"):\n        x = byname[name][\"signal\"][T.RAW_CHANNEL[s]].to_numpy()\n        row = {\"record\": name, \"signal\": s}\n        for order in (4, 2):\n            y = T.bandpass(x, T.FULL_BAND, order)\n            f, t, S = ss.spectrogram(y, fs=20, window=\"hann\", nperseg=256, noverlap=192)\n            p = S.mean(1)\n            row[f\"B1 power fraction, order {order}\"] = (p[(f >= 1.0) & (f <= 2.2)].sum()\n                                                        / p[(f >= 0.08) & (f <= 5.0)].sum())\n        fr, P = T.spectrum(T.bandpass(x, T.FULL_BAND, 4))\n        row[\"PA B1, entire signal\"] = T.band_measures(fr, P, T.BANDS[\"B1\"])[\"PA\"]\n        rows.append(row)\nsp = pd.DataFrame(rows)\nprint(sp.round(4).to_string(index=False))\nfor col in sp.columns[2:]:\n    for s in (\"S3\", \"TOCO\"):\n        a = sp[(sp.record == \"tpehgt_t011\") & (sp.signal == s)][col].item()\n        b = sp[(sp.record == \"tpehgt_p006\") & (sp.signal == s)][col].item()\n        print(f\"{col}, {s}: term / preterm = {a / b:.2f}\")\n''', [\"claim:fig5-6-example-spectrograms\"])\ncode('''\nfig, axes = plt.subplots(2, 2, figsize=(11, 6), sharex=True, sharey=True)\nfor i, name in enumerate((\"tpehgt_p006\", \"tpehgt_t011\")):\n    for j, s in enumerate((\"S3\", \"TOCO\")):\n        y = T.bandpass(byname[name][\"signal\"][T.RAW_CHANNEL[s]].to_numpy(), T.FULL_BAND, 4)\n        f, t, S = ss.spectrogram(y, fs=20, window=\"hann\", nperseg=256, noverlap=192)\n        axes[j, i].pcolormesh(t / 60, f, 10 * np.log10(S + 1e-12), shading=\"auto\",\n                              vmin=np.percentile(10 * np.log10(S + 1e-12), 5))\n        axes[j, i].set_title(f\"{name} {s}\")\n        axes[j, i].set_ylim(0, 5)\naxes[1, 0].set_xlabel(\"min\"); axes[1, 1].set_xlabel(\"min\"); axes[0, 0].set_ylabel(\"Hz\"); axes[1, 0].set_ylabel(\"Hz\")\nplt.tight_layout(); plt.show()\nprint(\"All frequencies from 0 to 5 Hz and the whole 30 min are shown; colour in dB, clipped below the 5th percentile.\")\n''', [\"claim:fig5-6-example-spectrograms\"])\nresult(\"fig5-6-example-spectrograms\")\n\n# -------------------------------------------------------------------------------- fig7\nsection(\"fig7-b1-peak-frequency\", \"In term nonlabor contraction intervals the main component in band B1 lies \"\n        \"between about 1.2 Hz (72 bpm) and 1.5 Hz (90 bpm).\")\ncode('''\ntn = feat[(feat.group == \"term nonlabor\") & (feat.type == \"contraction\") & feat.signal.isin([\"S2\", \"S3\", \"TOCO\"])]\npk = tn.peakf_B1\nlo, hi = np.percentile(pk, [10, 90])\nprint(f\"{len(pk)} interval-signal values ({tn.record.nunique()} records)\")\nprint(f\"(a) 10th to 90th percentile: {lo:.3f} to {hi:.3f} Hz; (b) minimum to maximum: {pk.min():.3f} to {pk.max():.3f} Hz\")\nprint(\"median\", round(pk.median(), 3), \"Hz\")\nprint(tn.groupby(\"signal\").peakf_B1.describe(percentiles=[0.1, 0.5, 0.9]).round(3).to_string())\nprint(tn.groupby(\"record\").peakf_B1.median().round(3).to_string())\nfor name, (a, b) in {\"(a)\": (lo, hi), \"(b)\": (pk.min(), pk.max())}.items():\n    print(name, \"within 1.08 to 1.65 Hz:\", bool(a >= 1.08 and b <= 1.65),\n          \"| lower end within 1.2 +- 0.12:\", bool(abs(a - 1.2) <= 0.12),\n          \"| upper end within 1.5 +- 0.15:\", bool(abs(b - 1.5) <= 0.15))\nprint(\"values below 1.08 Hz:\", int((pk < 1.08).sum()), \"above 1.65 Hz:\", int((pk > 1.65).sum()))\n''', [\"claim:fig7-b1-peak-frequency\"])\nresult(\"fig7-b1-peak-frequency\")\n\n# -------------------------------------------------------------------------------- harmonics\nsection(\"harmonics-b2-b3\", \"The peaks in bands B2 and B3 are the second and third harmonics of the B1 peak.\")\ncode('''\nH = feat[(feat.group == \"term nonlabor\") & feat.signal.isin([\"S2\", \"S3\"])]\nrows, sel = [], []\nfor (s, ty), g in H.groupby([\"signal\", \"type\"]):\n    g = g[g.PA_B1 >= g.PA_B1.median()].copy()\n    g[\"h2\"] = (g.peakf_B2 - 2 * g.peakf_B1).abs() <= 0.1\n    g[\"h3\"] = (g.peakf_B3 - 3 * g.peakf_B1).abs() <= 0.1\n    sel.append(g)\n    rows.append({\"signal\": s, \"type\": ty, \"intervals\": len(g), \"2nd matched\": g.h2.mean(),\n                 \"3rd matched\": g.h3.mean(), \"both\": (g.h2 & g.h3).mean()})\nsel = pd.concat(sel)\nprint(pd.DataFrame(rows).round(3).to_string(index=False))\nboth = (sel.h2 & sel.h3)\nprint(f\"\\\\nboth harmonics matched in {both.sum()} of {len(sel)} intervals ({both.mean():.3f})\")\nprint(\"|B2 peak - 2 x B1 peak| (Hz), median\", round((sel.peakf_B2 - 2 * sel.peakf_B1).abs().median(), 3),\n      \"; |B3 peak - 3 x B1 peak|, median\", round((sel.peakf_B3 - 3 * sel.peakf_B1).abs().median(), 3))\n# Reference: the same rule on preterm nonlabor intervals, where the paper sees weak B1 activity.\nP = feat[(feat.group == \"preterm nonlabor\") & feat.signal.isin([\"S2\", \"S3\"])]\nref = []\nfor (s, ty), g in P.groupby([\"signal\", \"type\"]):\n    g = g[g.PA_B1 >= g.PA_B1.median()]\n    ref.append(((g.peakf_B2 - 2 * g.peakf_B1).abs() <= 0.1) & ((g.peakf_B3 - 3 * g.peakf_B1).abs() <= 0.1))\nref = pd.concat(ref)\nprint(f\"reference, preterm nonlabor: both matched in {ref.sum()} of {len(ref)} ({ref.mean():.3f})\")\n''', [\"claim:harmonics-b2-b3\"])\nresult(\"harmonics-b2-b3\")\n\n# -------------------------------------------------------------------------------- table 1\nTABLE1 = '''\nEXPECTED_T1 = {\n    \"contraction\": [[0.045, 0.015, 0.026, 0.015], [0.054, 0.024, 0.050, 0.025],\n                    [0.076, 0.038, 0.062, 0.123], [0.060, 0.039, 0.065, 0.013]],\n    \"dummy\": [[0.144, 0.024, 0.065, 0.015], [0.148, 0.029, 0.058, 0.016],\n              [0.251, 0.096, 0.132, 0.084], [0.328, 0.055, 0.167, 0.019]]}\nGROUPS = %s\n\n\ndef medians(F, ty):\n    return F[F.type == ty].groupby([\"group\", \"signal\"]).PA_B1.median().unstack().loc[GROUPS, T.SIGNALS]\n\n\ndef table1(ty):\n    exp = pd.DataFrame(EXPECTED_T1[ty], index=GROUPS, columns=T.SIGNALS)\n    out = {}\n    for name, F in [(\"main (order 4, FFT of the interval)\", feat)] + list(variants.items()):\n        m = medians(F, ty)\n        ok = (m - exp).abs() <= 0.1 * exp + 1e-12\n        order_ok = all((m[s].rank().values == exp[s].rank().values).all() for s in T.SIGNALS)\n        out[name] = (m, ok, order_ok)\n        print(f\"{name}: {int(ok.values.sum())} of 16 within 10%%; group order as printed in every signal: {order_ok}\")\n    m, ok, _ = out[\"main (order 4, FFT of the interval)\"]\n    print(\"\\\\nmain reading, measured (expected):\")\n    print(pd.DataFrame({s: [f\"{m.loc[g, s]:.3f} ({exp.loc[g, s]:.3f}){'' if ok.loc[g, s] else ' x'}\"\n                            for g in GROUPS] for s in T.SIGNALS}, index=GROUPS).to_string())\n    n = F[F.type == ty].groupby(\"group\").record.size() // 4\n    print(\"\\\\nintervals per group:\", n.to_dict())\n    return out\n''' % GROUPS\n\nsection(\"table1-contraction-pa-b1\", \"Median PA in B1 of contraction intervals per group (preterm nonlabor, \"\n        \"preterm labor, term nonlabor, term labor) and signal (S1, S2, S3, TOCO) are as printed in Table 1.\")\ncode(TABLE1 + '''\nt1c = table1(\"contraction\")\n''', [\"claim:table1-contraction-pa-b1\"])\nresult(\"table1-contraction-pa-b1\")\n\nsection(\"table1-dummy-pa-b1\", \"Median PA in B1 of dummy intervals per group and signal are as printed in Table 1.\")\ncode('''\nt1d = table1(\"dummy\")\n''', [\"claim:table1-dummy-pa-b1\"])\nresult(\"table1-dummy-pa-b1\")\n\ncode('''\nfig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)\nfor ax, ty in zip(axes, (\"contraction\", \"dummy\")):\n    data, labels = [], []\n    for s in T.SIGNALS:\n        for g in GROUPS:\n            data.append(feat[(feat.type == ty) & (feat.signal == s) & (feat.group == g)].PA_B1)\n            labels.append(f\"{s} {g.replace('preterm', 'P').replace('term', 'T').replace('nonlabor', 'NL').replace('labor', 'L')}\")\n    ax.boxplot(data, whis=(10, 90), showfliers=False)\n    ax.set_xticks(range(1, len(labels) + 1), labels, rotation=90, fontsize=7)\n    ax.set_title(f\"PA in B1, {ty} intervals\")\n    ax.set_ylim(0, 1)\nplt.tight_layout(); plt.show()\nprint(\"Whiskers at the 10th and 90th percentiles, as in Fig 13; outliers not drawn. Range of PA in B1:\",\n      round(feat.PA_B1.min(), 4), \"to\", round(feat.PA_B1.max(), 4), \"; all within the axes.\")\n''', [\"claim:table1-dummy-pa-b1\"])\n\n# -------------------------------------------------------------------------------- ratios\nsection(\"table1-ratio-toco-s2\", \"The ratio of the median PA in B1 of term nonlabor to preterm nonlabor intervals \"\n        \"is highest in TOCO and next in S2, for both interval types (8.2 and 2.533 for contraction, 5.6 and 4.0 \"\n        \"for dummy intervals); the same order holds for the ratio of the term nonlabor median to the larger of \"\n        \"the two preterm medians (4.920 and 1.583 for contraction, 5.250 and 3.310 for dummy intervals).\")\ncode('''\nexp_ratio = {(\"contraction\", \"nonlabor\"): (8.2, 2.533), (\"dummy\", \"nonlabor\"): (5.6, 4.0),\n             (\"contraction\", \"max\"): (4.920, 1.583), (\"dummy\", \"max\"): (5.250, 3.310)}\nrows = []\nfor name, F in [(\"main\", feat)] + list(variants.items()):\n    for ty in (\"contraction\", \"dummy\"):\n        m = medians(F, ty)\n        for kind in (\"nonlabor\", \"max\"):\n            den = m.loc[\"preterm nonlabor\"] if kind == \"nonlabor\" else m.loc[[\"preterm nonlabor\", \"preterm labor\"]].max()\n            ratio = m.loc[\"term nonlabor\"] / den\n            order = list(ratio.sort_values(ascending=False).index)\n            e_toco, e_s2 = exp_ratio[(ty, kind)]\n            rows.append({\"reading\": name, \"type\": ty, \"ratio\": kind, **ratio.round(3).to_dict(),\n                         \"order\": \" > \".join(order), \"TOCO 1st, S2 2nd\": order[:2] == [\"TOCO\", \"S2\"],\n                         \"TOCO within\": abs(ratio[\"TOCO\"] - e_toco) <= 0.1 * e_toco,\n                         \"S2 within\": abs(ratio[\"S2\"] - e_s2) <= 0.1 * e_s2})\nrat = pd.DataFrame(rows)\nprint(rat.to_string(index=False))\nmain = rat[rat.reading == \"main\"]\nprint(\"\\\\nmain reading: order holds in\", int(main[\"TOCO 1st, S2 2nd\"].sum()), \"of 4; values within tolerance\",\n      int(main[\"TOCO within\"].sum() + main[\"S2 within\"].sum()), \"of 8\")\n''', [\"claim:table1-ratio-toco-s2\"])\nresult(\"table1-ratio-toco-s2\")\n\n# -------------------------------------------------------------------------------- fig13 dummy above\nsection(\"fig13-dummy-above-contraction\", \"In the EHG signals the median PA in B1 is higher for dummy than for \"\n        \"contraction intervals in all four groups, while for TOCO it is comparable between the two interval types.\")\ncode('''\nfor name, F in [(\"main\", feat)] + list(variants.items()):\n    mc, mdm = medians(F, \"contraction\"), medians(F, \"dummy\")\n    ehg = (mdm[[\"S1\", \"S2\", \"S3\"]] > mc[[\"S1\", \"S2\", \"S3\"]])\n    toco = mdm[\"TOCO\"] / mc[\"TOCO\"]\n    print(f\"{name}: EHG pairs with dummy above contraction {int(ehg.values.sum())} of 12; \"\n          f\"TOCO dummy/contraction ratios {toco.round(2).to_dict()}; all within 0.58 to 1.61: \"\n          f\"{bool(((toco >= 0.58) & (toco <= 1.61)).all())}\")\nmc, mdm = medians(feat, \"contraction\"), medians(feat, \"dummy\")\nprint(\"\\\\nmain reading, dummy / contraction median ratio:\")\nprint((mdm / mc).round(2).to_string())\n''', [\"claim:fig13-dummy-above-contraction\"])\nresult(\"fig13-dummy-above-contraction\")\n\nsection(\"fig13-s1-strongest-dummy\", \"The influence of the maternal heart (PA in B1) is strongest in signal S1 \"\n        \"for dummy intervals.\")\ncode('''\nfor name, F in [(\"main\", feat)] + list(variants.items()):\n    m = medians(F, \"dummy\")\n    print(f\"{name}: S1 highest in\", int((m[\"S1\"] > m[[\"S2\", \"S3\", \"TOCO\"]].max(axis=1)).sum()), \"of 4 groups\")\nprint(medians(feat, \"dummy\").round(3).to_string())\n''', [\"claim:fig13-s1-strongest-dummy\"])\nresult(\"fig13-s1-strongest-dummy\")\n\n# -------------------------------------------------------------------------------- t-test\nsection(\"term-above-preterm-pa-b1\", \"The maternal heart activity in B1 is much stronger for term than for \"\n        \"preterm contraction and dummy intervals; the two-sample t-test separates preterm from term intervals on \"\n        \"PA in B1 for S2, S3 and TOCO.\")\ncode('''\ndef pa_b1_task(ty, signals=T.SIGNALS):\n    W = T.wide(feat[(feat.type == ty) & (feat.rectype != \"Non-pregnant\")], signals, [\"PA_B1\"])\n    W = W.merge(groups[[\"record\", \"rectype\"]], on=\"record\")\n    return W[[f\"{s} PA_B1\" for s in signals]].to_numpy(), (W.rectype == \"Preterm\").to_numpy().astype(int)\n\nprinted_p = {(\"contraction\", \"S2\"): \"<=1e-3\", (\"contraction\", \"S3\"): \"0.002\", (\"contraction\", \"TOCO\"): \"<=1e-3\",\n             (\"dummy\", \"S2\"): \"<=1e-3\", (\"dummy\", \"S3\"): \"<=1e-3\", (\"dummy\", \"TOCO\"): \"<=1e-3\"}\nrows = []\nfor off in OFFSETS:\n    for ty in (\"contraction\", \"dummy\"):\n        X, y = pa_b1_task(ty)\n        Xb, yb = T.smote(X, y, seed_of(\"term-above-preterm-pa-b1\", off))\n        for j, s in enumerate(T.SIGNALS):\n            term, pre = Xb[yb == 0, j], Xb[yb == 1, j]\n            raw = stats.ttest_ind(X[y == 0, j], X[y == 1, j])\n            rows.append({\"offset\": off, \"type\": ty, \"signal\": s, \"n\": f\"{len(pre)}/{len(term)}\",\n                         \"term mean\": term.mean(), \"preterm mean\": pre.mean(),\n                         \"p\": stats.ttest_ind(term, pre).pvalue,\n                         \"p unbalanced 47/53\": raw.pvalue,\n                         \"term median\": np.median(X[y == 0, j]), \"preterm median\": np.median(X[y == 1, j]),\n                         \"printed p\": printed_p.get((ty, s), \"\")})\ntt = pd.DataFrame(rows)\ntt[\"holds\"] = (tt[\"term mean\"] > tt[\"preterm mean\"]) & (tt.p < 0.01)\nprint(tt[tt.offset == 0].round(4).to_string(index=False))\njudged = tt[tt.signal != \"S1\"]\nprint(\"\\\\ncases holding (S2, S3, TOCO x 2 types) per seed offset:\", judged.groupby(\"offset\").holds.sum().to_dict())\nprint(\"p range over the five seeds:\")\nprint(judged.groupby([\"type\", \"signal\"]).p.agg([\"min\", \"max\"]).to_string())\n''', [\"claim:term-above-preterm-pa-b1\"])\nresult(\"term-above-preterm-pa-b1\")\n\nsection(\"fig13-term-labor-drop\", \"The activity in B1 does not change much from preterm nonlabor to preterm labor, \"\n        \"is highest for term nonlabor, and drops in S2, S3 and TOCO for term labor.\")\ncode('''\nfor name, F in [(\"main\", feat)] + list(variants.items()):\n    res = []\n    for ty in (\"contraction\", \"dummy\"):\n        m = medians(F, ty)\n        res.append(m.loc[\"term labor\", \"TOCO\"] < 0.5 * m.loc[\"term nonlabor\", \"TOCO\"])\n        res.append(m.loc[\"term nonlabor\", \"TOCO\"] > m.loc[[\"preterm nonlabor\", \"preterm labor\"], \"TOCO\"].max())\n    print(f\"{name}: TOCO conditions (contraction drop, contraction above preterm, dummy drop, dummy above preterm):\", res)\nfor ty in (\"contraction\", \"dummy\"):\n    m = medians(feat, ty)\n    print(f\"\\\\n{ty}, main reading: term labor / term nonlabor median\", (m.loc[\"term labor\"] / m.loc[\"term nonlabor\"]).round(2).to_dict())\n    print(\"  preterm labor / preterm nonlabor\", (m.loc[\"preterm labor\"] / m.loc[\"preterm nonlabor\"]).round(2).to_dict())\n    print(\"  term nonlabor highest of the four groups:\", (m.idxmax() == \"term nonlabor\").to_dict())\n''', [\"claim:fig13-term-labor-drop\"])\nresult(\"fig13-term-labor-drop\")\n\n# -------------------------------------------------------------------------------- fig15\nsection(\"fig15-nonpregnant-like-preterm\", \"The distributions of PA in B1 of non-pregnant dummy intervals are \"\n        \"comparable to those of preterm contraction and dummy intervals.\")\ncode('''\nnpd = feat[feat.rectype == \"Non-pregnant\"].groupby(\"signal\").PA_B1.median()\nrows = []\nfor reading, types in [(\"(a) contraction\", [\"contraction\"]), (\"(a) dummy\", [\"dummy\"]),\n                       (\"(b) pooled\", [\"contraction\", \"dummy\"])]:\n    F = feat[feat.type.isin(types)]\n    pre = F[F.rectype == \"Preterm\"].groupby(\"signal\").PA_B1.median()\n    term = F[F.rectype == \"Term\"].groupby(\"signal\").PA_B1.median()\n    for s in T.SIGNALS:\n        rows.append({\"reading\": reading, \"signal\": s, \"non-pregnant\": npd[s], \"preterm\": pre[s], \"term\": term[s],\n                     \"closer to preterm\": abs(npd[s] - pre[s]) < abs(npd[s] - term[s])})\nf15 = pd.DataFrame(rows)\nprint(f15.round(4).to_string(index=False))\nprint(\"\\\\nsignals closer to preterm:\", f15.groupby(\"reading\", sort=False)[\"closer to preterm\"].sum().to_dict())\n''', [\"claim:fig15-nonpregnant-like-preterm\"])\nresult(\"fig15-nonpregnant-like-preterm\")\n\nsection(\"fig15-dummy-more-separable\", \"For separating preterm from term intervals, PA in B1 of dummy intervals \"\n        \"offers higher separability than that of contraction intervals for each signal.\")\ncode('''\nexp_cb = {(\"contraction\", \"S2\"): 0.147, (\"contraction\", \"S3\"): 0.054, (\"contraction\", \"TOCO\"): 0.276,\n          (\"dummy\", \"S2\"): 0.326, (\"dummy\", \"S3\"): 0.178, (\"dummy\", \"TOCO\"): 0.399}\nrows = []\nfor off in OFFSETS:\n    for ty in (\"contraction\", \"dummy\"):\n        X, y = pa_b1_task(ty)\n        Xb, yb = T.smote(X, y, seed_of(\"fig15-dummy-more-separable\", off))\n        for j, s in enumerate(T.SIGNALS):\n            rows.append({\"offset\": off, \"type\": ty, \"signal\": s,\n                         \"CB\": T.bhattacharyya(Xb[yb == 0, j], Xb[yb == 1, j]),\n                         \"CB unbalanced\": T.bhattacharyya(X[y == 0, j], X[y == 1, j]),\n                         \"expected\": exp_cb.get((ty, s), np.nan)})\ncb = pd.DataFrame(rows)\npiv = cb.pivot_table(index=[\"offset\", \"signal\"], columns=\"type\", values=\"CB\")\npiv[\"dummy higher\"] = piv.dummy > piv.contraction\nprint(piv.loc[0].round(3).to_string())\nprint(\"\\\\nsignals with dummy higher, per seed offset:\", piv.groupby(level=0)[\"dummy higher\"].sum().to_dict())\nc0 = cb[cb.offset == 0].dropna()\nc0 = c0.assign(within=(c0.CB - c0.expected).abs() <= 0.1 * c0.expected)\nprint(\"\\\\nTable 2 values (seed offset 0):\")\nprint(c0.round(3).to_string(index=False))\nprint(\"CB range over five seeds:\", cb.groupby([\"type\", \"signal\"]).CB.agg([\"min\", \"max\"]).round(3).to_dict(\"index\"))\n''', [\"claim:fig15-dummy-more-separable\"])\nresult(\"fig15-dummy-more-separable\")\n\n# -------------------------------------------------------------------------------- fig16\nsection(\"fig16-se-b1-toco\", \"Sample entropy in B1 of the TOCO signal is highest for non-pregnant dummy intervals, \"\n        \"and for pregnant women it is low and lower than the sample entropy in B1 of S1, S2 and S3.\")\ncode('''\nF = feat.assign(g=np.where(feat.rectype == \"Non-pregnant\", \"non-pregnant dummy\",\n                           feat.rectype.str.lower() + \" \" + feat.type))\nfor col, label in [(\"SE_B1\", \"O1 a, r = 0.15 SD\"), (\"SEabs_B1\", \"O1 b, r = 0.15 mV\")]:\n    m = F.groupby([\"g\", \"signal\"])[col].median().unstack()[T.SIGNALS]\n    i = m.loc[\"non-pregnant dummy\", \"TOCO\"] > m.loc[\"non-pregnant dummy\", [\"S1\", \"S2\", \"S3\"]].max()\n    ii = m.loc[\"non-pregnant dummy\", \"TOCO\"] > m.drop(\"non-pregnant dummy\")[\"TOCO\"].max()\n    iii = (m.drop(\"non-pregnant dummy\")[\"TOCO\"] < m.drop(\"non-pregnant dummy\")[[\"S1\", \"S2\", \"S3\"]].min(axis=1))\n    print(f\"{label}: (i) {bool(i)}, (ii) {bool(ii)}, (iii) per pregnant group {iii.to_dict()}\")\n    print(m.round(3).to_string(), \"\\\\n\")\n''', [\"claim:fig16-se-b1-toco\"])\nresult(\"fig16-se-b1-toco\")\n\n# -------------------------------------------------------------------------------- table 2\nsection(\"table2-pa-top-ranked\", \"Ranked by the Bhattacharyya criterion, the most significant individual features \"\n        \"for separating preterm from term intervals are the PA features of B1, B2 and B3, especially from dummy \"\n        \"intervals.\")\ncode('''\ndef task(types, sigs, pos, neg, cols=T.FEATURES):\n    \"\"\"Feature matrix of one classification task; pos and neg are lists of groups.\"\"\"\n    F = feat[feat.type.isin(types)]\n    W = T.wide(F, sigs, cols).merge(groups[[\"record\", \"group\"]], on=\"record\")\n    W = W[W.group.isin(pos + neg)]\n    names = [f\"{s} {c}\" for s in sigs for c in cols]\n    return W[names].to_numpy(), W.group.isin(pos).to_numpy().astype(int), names\n\nPRETERM = [\"preterm nonlabor\", \"preterm labor\"]\nTERM = [\"term nonlabor\", \"term labor\"]\nrank_rows = []\nfor off in OFFSETS:\n    for ty in (\"contraction\", \"dummy\"):\n        for sigs in ([\"S2\", \"S3\"], [\"S2\", \"TOCO\"]):\n            X, y, names_ = task([ty], sigs, PRETERM, TERM)\n            Xb, yb = T.smote(X, y, seed_of(\"table2-pa-top-ranked\", off))\n            cbv = pd.Series([T.bhattacharyya(Xb[yb == 0, j], Xb[yb == 1, j]) for j in range(X.shape[1])],\n                            index=names_).sort_values(ascending=False)\n            top = list(cbv.index[:5])\n            rank_rows.append({\"offset\": off, \"type\": ty, \"signals\": \"+\".join(sigs), \"top 5\": top,\n                              \"top 3 all PA\": all(\"PA\" in t for t in top[:3]), \"top 1 PA\": \"PA\" in top[0]})\n            if off == 0:\n                print(ty, \"+\".join(sigs), \"(seed offset 0):\", \", \".join(f\"{k} {v:.3f}\" for k, v in cbv.head(6).items()))\nrk = pd.DataFrame(rank_rows)\nprint()\nprint(rk[rk.offset == 0][[\"type\", \"signals\", \"top 3 all PA\", \"top 1 PA\"]].to_string(index=False))\nprint(\"\\\\nrankings with the top three all PA, per seed offset:\", rk.groupby(\"offset\")[\"top 3 all PA\"].sum().to_dict())\nprint(\"rankings with a PA feature first, per seed offset:\", rk.groupby(\"offset\")[\"top 1 PA\"].sum().to_dict())\nprint(\"S2 PA_B2 first:\", rk.assign(f=rk[\"top 5\"].str[0] == \"S2 PA_B2\").groupby(\"offset\").f.sum().to_dict())\n''', [\"claim:table2-pa-top-ranked\"])\nresult(\"table2-pa-top-ranked\")\n\n# -------------------------------------------------------------------------------- table 3\nsection(\"table3-pa-b1-classification\", \"QDA on PA in B1 alone separates preterm from term intervals; for nonlabor \"\n        \"intervals with S2 and TOCO, dummy intervals give the highest accuracy (Se 90%, Sp 63%, CA 76.83%, AUC \"\n        \"82.70%), above contraction intervals, and over all preterm and term intervals with S2 and TOCO contraction \"\n        \"intervals give the higher accuracy (CA 74.53%, against 70.75% for dummy intervals).\")\ncode('''\nexp3 = {(\"nonlabor\", \"contraction\", \"S2\"): 64.63, (\"nonlabor\", \"contraction\", \"TOCO\"): 73.49,\n        (\"nonlabor\", \"contraction\", \"S2+TOCO\"): 75.61, (\"nonlabor\", \"dummy\", \"S2\"): 74.39,\n        (\"nonlabor\", \"dummy\", \"TOCO\"): 71.95, (\"nonlabor\", \"dummy\", \"S2+TOCO\"): 76.83,\n        (\"all\", \"contraction\", \"S2\"): 66.04, (\"all\", \"contraction\", \"TOCO\"): 68.87,\n        (\"all\", \"contraction\", \"S2+TOCO\"): 74.53, (\"all\", \"dummy\", \"S2\"): 69.81,\n        (\"all\", \"dummy\", \"TOCO\"): 66.98, (\"all\", \"dummy\", \"S2+TOCO\"): 70.75}\nrows = []\nfor off in OFFSETS:\n    seed = seed_of(\"table3-pa-b1-classification\", off)\n    for tname, pos, neg in [(\"nonlabor\", [\"preterm nonlabor\"], [\"term nonlabor\"]), (\"all\", PRETERM, TERM)]:\n        for ty in (\"contraction\", \"dummy\"):\n            for sigs in ([\"S2\"], [\"TOCO\"], [\"S2\", \"TOCO\"]):\n                X, y, _ = task([ty], sigs, pos, neg, [\"PA_B1\"])\n                Xb, yb = T.smote(X, y, seed)\n                r = T.cv_qda(Xb, yb, np.random.default_rng(seed + 1))\n                rows.append({\"offset\": off, \"task\": tname, \"type\": ty, \"signals\": \"+\".join(sigs),\n                             \"n\": f\"{(yb == 1).sum()}/{(yb == 0).sum()}\", **r,\n                             \"CA expected\": exp3[(tname, ty, \"+\".join(sigs))]})\nt3 = pd.DataFrame(rows)\nt3[\"CA within\"] = (t3.CA - t3[\"CA expected\"]).abs() <= 0.1 * t3[\"CA expected\"]\nprint(t3[t3.offset == 0].drop(columns=\"offset\").round(2).to_string(index=False))\nz = t3[t3.offset == 0].set_index([\"task\", \"type\", \"signals\"])\nprint(\"\\\\nAUC, S2+TOCO, nonlabor dummy (exp 82.70): pooled\", round(z.loc[(\"nonlabor\", \"dummy\", \"S2+TOCO\"), \"AUC_pooled\"], 2),\n      \"per fold\", round(z.loc[(\"nonlabor\", \"dummy\", \"S2+TOCO\"), \"AUC_fold\"], 2))\nprint(\"AUC, S2+TOCO, all contraction (exp 76.82): pooled\", round(z.loc[(\"all\", \"contraction\", \"S2+TOCO\"), \"AUC_pooled\"], 2),\n      \"per fold\", round(z.loc[(\"all\", \"contraction\", \"S2+TOCO\"), \"AUC_fold\"], 2))\nr = z.loc[(\"nonlabor\", \"dummy\", \"S2+TOCO\")]\nprint(f\"Se/Sp nonlabor dummy S2+TOCO (exp 90/63): preterm positive {r.Se:.1f}/{r.Sp:.1f}; term positive {r.Sp:.1f}/{r.Se:.1f}\")\nsummary = []\nfor off, g in t3.groupby(\"offset\"):\n    z = g.set_index([\"task\", \"type\", \"signals\"])\n    summary.append({\"offset\": off, \"CA within (of 12)\": int(g[\"CA within\"].sum()),\n                    \"AUC nonlabor dummy within\": abs(z.loc[(\"nonlabor\", \"dummy\", \"S2+TOCO\"), \"AUC_pooled\"] - 82.70) <= 8.27,\n                    \"AUC all contraction within\": abs(z.loc[(\"all\", \"contraction\", \"S2+TOCO\"), \"AUC_pooled\"] - 76.82) <= 7.68,\n                    \"nonlabor: dummy CA > contraction\": z.loc[(\"nonlabor\", \"dummy\", \"S2+TOCO\"), \"CA\"] > z.loc[(\"nonlabor\", \"contraction\", \"S2+TOCO\"), \"CA\"],\n                    \"all: contraction CA > dummy\": z.loc[(\"all\", \"contraction\", \"S2+TOCO\"), \"CA\"] > z.loc[(\"all\", \"dummy\", \"S2+TOCO\"), \"CA\"]})\nprint(pd.DataFrame(summary).to_string(index=False))\n''', [\"claim:table3-pa-b1-classification\"])\nresult(\"table3-pa-b1-classification\")\n\n# -------------------------------------------------------------------------------- selection (tables 4, 6)\nmd('''\n## Feature selection (Tables 4 and 6)\n\nThe selection of M9 is rerun for the eight tasks of Table 4 and the eight of Table 6, each on its\nSMOTE-balanced set of the 22 features of its signal pair, under the claim's seed and four more.\nThe subsets printed in Tables 4 and 6 are written out below as reading O9 (a) for Tables 5 and 7.\n''')\ncode('''\nPAPER_T4 = {  # Table 4: features in rank order\n    (\"pt\", \"contraction\", \"S2+S3\"): [\"S2 PA_B1\", \"S2 MF_B0\", \"S2 SE_B2\", \"S3 PA_B3\", \"S3 MF_B1\", \"S3 PA_B1\",\n                                     \"S3 MF_B3\", \"S3 SE_B3\", \"S2 MF_B1\", \"S2 MF_B2\", \"S2 SE_B3\", \"S3 SE_B1\"],\n    (\"pt\", \"dummy\", \"S2+S3\"): [\"S2 PA_B1\", \"S2 SE_B3\", \"S2 SE_B2\", \"S2 MF_B1\", \"S3 MF_B0\", \"S3 MF_B1\",\n                               \"S2 SE_B1\", \"S3 PA_B1\", \"S2 MF_B0\", \"S3 SE_B2\", \"S2 PA_B1x\", \"S3 SE_B1\"],\n}\n''')\nmd('''\nThe cell above was a draft and is replaced by the parsed tables in the next cell.\n''')\ncells.pop(); cells.pop()\ncode('''\ndef from_ranks(ranks, sigs):\n    \"\"\"A row of Table 4 or 6 (22 ranks, '-' for not selected) to the features in rank order.\"\"\"\n    names_ = [f\"{s} {c}\" for s in sigs for c in T.FEATURES]\n    sel = [(int(r), n) for r, n in zip(ranks.split(\"|\"), names_) if r != \"-\"]\n    return [n for _, n in sorted(sel)]\n\n# Rows of Table 4 (preterm/term \"pt\", labor/nonlabor \"ln\") and Table 6 (non-pregnant against preterm\n# \"np-p\" or term \"np-t\"), copied from the paper; the column order is that of T.FEATURES per signal.\nT4 = {\n    (\"pt\", \"contraction\", \"S2+S3\"): \"-|2|-|9|-|1|3|10|11|-|-|12|5|-|-|6|4|-|-|-|8|7\",\n    (\"pt\", \"dummy\", \"S2+S3\"): \"-|9|7|4|11|1|3|-|2|-|5|-|12|6|8|10|-|-|-|-|-|-\",\n    (\"pt\", \"contraction\", \"S2+TOCO\"): \"-|1|-|-|-|2|6|-|7|-|-|4|8|5|3|-|-|9|-|-|-|-\",\n    (\"pt\", \"dummy\", \"S2+TOCO\"): \"-|9|5|3|-|1|6|-|7|-|4|2|8|11|-|-|-|-|10|-|-|-\",\n    (\"ln\", \"contraction\", \"S2+S3\"): \"5|4|-|3|-|2|8|-|11|6|-|12|9|-|-|-|-|10|-|1|7|-\",\n    (\"ln\", \"dummy\", \"S2+S3\"): \"-|-|9|7|-|11|1|-|2|4|8|-|-|3|-|-|5|-|-|6|10|-\",\n    (\"ln\", \"contraction\", \"S2+TOCO\"): \"-|2|9|8|7|-|3|-|4|-|-|1|5|6|-|-|10|-|-|-|-|-\",\n    (\"ln\", \"dummy\", \"S2+TOCO\"): \"-|6|-|-|-|8|1|-|3|-|-|5|7|4|-|-|2|-|-|-|-|-\",\n}\nT6 = {\n    (\"np-p\", \"contraction\", \"S2+S3\"): \"5|-|-|-|-|1|-|-|2|-|-|6|-|-|-|-|4|-|-|3|-|-\",\n    (\"np-p\", \"dummy\", \"S2+S3\"): \"1|-|-|-|-|-|-|-|3|-|-|2|-|-|-|-|-|-|-|-|-|-\",\n    (\"np-p\", \"contraction\", \"S2+TOCO\"): \"-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-\",\n    (\"np-p\", \"dummy\", \"S2+TOCO\"): \"-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-\",\n    (\"np-t\", \"contraction\", \"S2+S3\"): \"5|-|-|-|-|2|4|-|1|-|-|-|3|-|-|-|-|-|-|-|-|-\",\n    (\"np-t\", \"dummy\", \"S2+S3\"): \"1|-|-|-|-|2|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-\",\n    (\"np-t\", \"contraction\", \"S2+TOCO\"): \"-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-\",\n    (\"np-t\", \"dummy\", \"S2+TOCO\"): \"-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-\",\n}\nPAPER_SUBSETS = {k: from_ranks(v, k[2].split(\"+\")) for k, v in {**T4, **T6}.items()}\nfor k, v in PAPER_SUBSETS.items():\n    print(k, len(v), v)\n\nLABOR, NONLABOR = [\"preterm labor\", \"term labor\"], [\"preterm nonlabor\", \"term nonlabor\"]\n\n\ndef task_data(tname, ty, sigs):\n    if tname == \"pt\":\n        return task([ty], sigs, PRETERM, TERM)\n    if tname == \"ln\":\n        return task([ty], sigs, LABOR, NONLABOR)\n    # non-pregnant dummy (positive) against preterm or term intervals of one type\n    other = PRETERM if tname == \"np-p\" else TERM\n    F = feat[(feat.rectype == \"Non-pregnant\") | (feat.type == ty)]\n    W = T.wide(F, sigs, T.FEATURES).merge(groups[[\"record\", \"group\"]], on=\"record\")\n    W = W[W.group.isin([\"non-pregnant\"] + other)]\n    names_ = [f\"{s} {c}\" for s in sigs for c in T.FEATURES]\n    return W[names_].to_numpy(), (W.group == \"non-pregnant\").to_numpy().astype(int), names_\n\n\ndef balanced(tname, ty, sigs, claim, off):\n    X, y, names_ = task_data(tname, ty, sigs.split(\"+\"))\n    if tname in (\"np-p\", \"np-t\"):\n        # SMOTE raises the smaller class (preterm, 47) to 53; the 53 term intervals need none.\n        if (y == 0).sum() < (y == 1).sum():\n            Xb, yb = T.smote(X, y, seed_of(claim, off))\n        else:\n            Xb, yb = X, y\n    else:\n        Xb, yb = T.smote(X, y, seed_of(claim, off))\n    return Xb, yb, names_\n\n\nt_sel = time.time()\nSELECTION = {}\nfor claim, keys in [(\"table4-s2-se-b2-most-selected\", list(T4)), (\"table6-nonpregnant-one-toco-feature\", list(T6))]:\n    for off in OFFSETS:\n        for key in keys:\n            Xb, yb, names_ = balanced(*key, claim, off)\n            res = T.sfs_aggregate(Xb, yb, names_, np.random.default_rng(seed_of(claim, off) + 1))\n            SELECTION[(off,) + key] = {**res, \"n_pos\": int((yb == 1).sum()), \"n_neg\": int((yb == 0).sum())}\nprint(f\"selection: {len(SELECTION)} runs of 200 SFS each in {time.time() - t_sel:.0f} s\")\n''')\n\nsection(\"table4-s2-se-b2-most-selected\", \"Across the four preterm/term and labor/nonlabor tasks with two signal \"\n        \"variants, the most frequently and highest selected feature is the sample entropy of S2 in B2 (three times \"\n        \"first, twice second).\")\ncode('''\nsumm = []\nfor off in OFFSETS:\n    sel_lists = {k[1:]: SELECTION[k][\"selected\"] for k in SELECTION if k[0] == off and k[1] in (\"pt\", \"ln\")}\n    counts = pd.Series([f for v in sel_lists.values() for f in v]).value_counts()\n    top2 = pd.Series([f for v in sel_lists.values() for f in v[:2]]).value_counts()\n    s2se = sum(\"S2 SE_B2\" in v for v in sel_lists.values())\n    s2se_top2 = sum(\"S2 SE_B2\" in v[:2] for v in sel_lists.values())\n    others_top2 = top2.drop(\"S2 SE_B2\", errors=\"ignore\")\n    summ.append({\"offset\": off, \"S2 SE_B2 selected (of 8)\": s2se, \"S2 SE_B2 first or second\": s2se_top2,\n                 \"most often first or second (other)\": f\"{others_top2.index[0]} {others_top2.iloc[0]}\" if len(others_top2) else \"\",\n                 \"most often selected\": f\"{counts.index[0]} {counts.iloc[0]}\",\n                 \"S2 SE_B2 most often selected\": counts.get(\"S2 SE_B2\", 0) == counts.max(),\n                 \"reproduced\": s2se >= 6 and s2se_top2 >= 4 and (others_top2.max() if len(others_top2) else 0) <= s2se_top2})\n    if off == 0:\n        for k, v in sel_lists.items():\n            r = SELECTION[(0,) + k]\n            print(k, f\"{r['n_pos']}/{r['n_neg']}\", f\"n={r['n']}\", v, f\"holdout MCE {r['test_mce']:.3f}\")\n            print(\"   paper:\", PAPER_SUBSETS[k])\nprint()\nprint(pd.DataFrame(summ).to_string(index=False))\n''', [\"claim:table4-s2-se-b2-most-selected\"])\nresult(\"table4-s2-se-b2-most-selected\")\n\nsection(\"table6-nonpregnant-one-toco-feature\", \"To separate non-pregnant dummy intervals from pregnant intervals, few \"\n        \"features are selected, with sample entropies among them in every task; with S2 and TOCO a single feature, \"\n        \"the TOCO sample entropy in B2 or B3, is selected in every task; with S2 and S3 more features are needed \"\n        \"against preterm (6 contraction, 3 dummy) than against term (5, 2).\")\ncode('''\nexp6 = {(\"np-p\", \"contraction\"): 6, (\"np-p\", \"dummy\"): 3, (\"np-t\", \"contraction\"): 5, (\"np-t\", \"dummy\"): 2}\nsumm = []\nfor off in OFFSETS:\n    toco_ok, counts_ok, se_every = 0, 0, 0\n    for key in T6:\n        r = SELECTION[(off,) + key]\n        se_every += any(\"SE\" in f for f in r[\"selected\"])\n        if key[2] == \"S2+TOCO\":\n            toco_ok += r[\"n\"] == 1 and r[\"selected\"][0] in (\"TOCO SE_B2\", \"TOCO SE_B3\")\n        else:\n            counts_ok += abs(r[\"n\"] - exp6[key[:2]]) <= 1\n        if off == 0:\n            print(key, f\"{r['n_pos']}/{r['n_neg']}\", f\"n={r['n']}\", r[\"selected\"], f\"holdout MCE {r['test_mce']:.3f}\",\n                  \"| paper:\", PAPER_SUBSETS[key])\n    summ.append({\"offset\": off, \"S2+TOCO single TOCO SE_B2/B3 (of 4)\": toco_ok,\n                 \"S2+S3 counts within 1 (of 4)\": counts_ok, \"tasks with an SE selected (of 8)\": se_every})\nprint()\nprint(pd.DataFrame(summ).to_string(index=False))\nc = SELECTION[(0, \"np-p\", \"contraction\", \"S2+TOCO\")]\nprint(\"\\\\nselection frequencies, np-p contraction S2+TOCO (seed offset 0):\", dict(list(c[\"freq\"].items())[:5]))\nprint(\"mean CV MCE by number of features, first five:\", np.round(c[\"mean_curve\"][:5], 4))\n''', [\"claim:table6-nonpregnant-one-toco-feature\"])\nresult(\"table6-nonpregnant-one-toco-feature\")\n\n# -------------------------------------------------------------------------------- tables 5 and 7\ncode('''\ndef classify(claim, tasks, sel_claim):\n    rows = []\n    for off in OFFSETS:\n        rng = np.random.default_rng(seed_of(claim, off))\n        for key in tasks:\n            Xb, yb, names_ = balanced(*key, sel_claim, off)\n            for reading, subset in [(\"(a) paper's subset\", PAPER_SUBSETS[key]),\n                                    (\"(b) selection rerun\", SELECTION[(off,) + key][\"selected\"])]:\n                cols = [names_.index(f) for f in subset]\n                r = T.cv_qda(Xb[:, cols], yb, rng)\n                rows.append({\"offset\": off, \"task\": key[0], \"type\": key[1], \"signals\": key[2], \"reading\": reading,\n                             \"features\": len(cols), **r})\n    return pd.DataFrame(rows)\n''')\n\nsection(\"table5ab-preterm-term-classification\", \"With features chosen by selection, preterm and term intervals are \"\n        \"classified with CA 88.68% (contraction) and 88.79% (dummy) using S2 and S3, and 90.57% and 91.51% using S2 \"\n        \"and TOCO; dummy intervals give higher accuracy than contraction intervals in both variants.\")\ncode('''\nexp5 = {(\"pt\", \"contraction\", \"S2+S3\"): (88.68, 94.04), (\"pt\", \"dummy\", \"S2+S3\"): (88.79, 95.85),\n        (\"pt\", \"contraction\", \"S2+TOCO\"): (90.57, 95.65), (\"pt\", \"dummy\", \"S2+TOCO\"): (91.51, 95.56),\n        (\"ln\", \"contraction\", \"S2+S3\"): (88.82, 87.79), (\"ln\", \"dummy\", \"S2+S3\"): (93.42, 95.02),\n        (\"ln\", \"contraction\", \"S2+TOCO\"): (92.11, 96.14), (\"ln\", \"dummy\", \"S2+TOCO\"): (92.11, 94.61)}\n\n\ndef judge5(df, tname):\n    out = []\n    for (off, reading), g in df[df.task == tname].groupby([\"offset\", \"reading\"]):\n        z = g.set_index([\"task\", \"type\", \"signals\"])\n        within = 0\n        for key, (ca, auc) in exp5.items():\n            if key[0] != tname:\n                continue\n            within += (abs(z.loc[key, \"CA\"] - ca) <= 0.1 * ca) + (abs(z.loc[key, \"AUC_pooled\"] - auc) <= 0.1 * auc)\n        d = {s: z.loc[(tname, \"dummy\", s), \"CA\"] - z.loc[(tname, \"contraction\", s), \"CA\"] for s in (\"S2+S3\", \"S2+TOCO\")}\n        out.append({\"offset\": off, \"reading\": reading, \"values within (of 8)\": within,\n                    \"dummy - contraction CA, S2+S3\": round(d[\"S2+S3\"], 2),\n                    \"dummy - contraction CA, S2+TOCO\": round(d[\"S2+TOCO\"], 2)})\n    return pd.DataFrame(out)\n\nc5ab = classify(\"table5ab-preterm-term-classification\", [k for k in T4 if k[0] == \"pt\"], \"table4-s2-se-b2-most-selected\")\nshow = c5ab[c5ab.offset == 0].copy()\nshow[\"expected CA/AUC\"] = [exp5[(r.task, r.type, r.signals)] for r in show.itertuples()]\nprint(show.drop(columns=\"offset\").round(2).to_string(index=False))\nprint()\nprint(judge5(c5ab, \"pt\").to_string(index=False))\n''', [\"claim:table5ab-preterm-term-classification\"])\nresult(\"table5ab-preterm-term-classification\")\n\nsection(\"table5cd-labor-nonlabor-classification\", \"Labor and nonlabor intervals are classified with CA 88.82% \"\n        \"(contraction) and 93.42% (dummy) using S2 and S3, and 92.11% for both interval types using S2 and TOCO.\")\ncode('''\nc5cd = classify(\"table5cd-labor-nonlabor-classification\", [k for k in T4 if k[0] == \"ln\"], \"table4-s2-se-b2-most-selected\")\nshow = c5cd[c5cd.offset == 0].copy()\nshow[\"expected CA/AUC\"] = [exp5[(r.task, r.type, r.signals)] for r in show.itertuples()]\nprint(show.drop(columns=\"offset\").round(2).to_string(index=False))\nprint()\nprint(judge5(c5cd, \"ln\").to_string(index=False))\n''', [\"claim:table5cd-labor-nonlabor-classification\"])\nresult(\"table5cd-labor-nonlabor-classification\")\n\nsection(\"table7-nonpregnant-classification\", \"Non-pregnant dummy intervals are separated from preterm and term \"\n        \"contraction and dummy intervals with CA of 100% in every task except non-pregnant against preterm \"\n        \"contraction intervals with S2 and S3 (CA 99.06%, AUC 99.78%).\")\ncode('''\nc7 = classify(\"table7-nonpregnant-classification\", list(T6), \"table6-nonpregnant-one-toco-feature\")\nprint(c7[c7.offset == 0].drop(columns=\"offset\").round(2).to_string(index=False))\nj7 = c7.groupby([\"offset\", \"reading\"]).agg(at_least_98=(\"CA\", lambda v: int((v >= 98).sum())),\n                                            lowest_CA=(\"CA\", \"min\")).reset_index()\nprint()\nprint(j7.round(2).to_string(index=False))\nk = c7[(c7.task == \"np-p\") & (c7.type == \"contraction\") & (c7.signals == \"S2+S3\")]\nprint(\"\\\\nnp against preterm contraction, S2+S3 (exp CA 99.06, AUC 99.78):\")\nprint(k[[\"offset\", \"reading\", \"CA\", \"AUC_pooled\", \"AUC_fold\"]].round(2).to_string(index=False))\n''', [\"claim:table7-nonpregnant-classification\"])\nresult(\"table7-nonpregnant-classification\")\n\nmd(open(\"/tmp/claude/tpehgdb.md\").read())\n\nmd(open(\"/tmp/claude/summary.md\").read())\ncode('''\nprint(f\"notebook ran in {(time.time() - started) / 60:.1f} min\")\n''')\n\nnb = new_notebook(cells=cells)\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbformat.write(nb, \"entries/jager-2018/reproduce_jager_2018.ipynb\")\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
a=s.index("code('''\nPAPER_T4 = {")
b=s.index("cells.pop(); cells.pop()\n")+len("cells.pop(); cells.pop()\n")
s=s[:a]+s[b:]
s=s.replace('n = F[F.type == ty].groupby("group").record.size() // 4','n = feat[feat.type == ty].groupby("group").record.size() // 4')
open('build_nb.py','w').write(s)
EOF
echo "# header" > header.md; echo "## tpehgdb" > tpehgdb.md; echo "## Summary" > summary.md
. $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/jager-2018 && date -u && time jupyter nbconvert --version 2>/dev/null; python -c "import nbclient" && echo ok
```

```
93 cells
Thu Dec  3 02:18:30 UTC 2026

real	0m0.092s
user	0m0.077s
sys	0m0.015s
ok
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/runnb.py <<'EOF'
import sys, nbformat, time
from nbclient import NotebookClient
nb = nbformat.read('reproduce_jager_2018.ipynb', 4)
if len(sys.argv) > 2:
    nb.cells.insert(1, nbformat.v4.new_code_cell("import functools, tpehgt as T\nT.sfs_aggregate = functools.partial(T.sfs_aggregate, runs=%s)" % sys.argv[2]))
t = time.time()
try:
    NotebookClient(nb, timeout=7200, kernel_name='python3', resources={'metadata': {'path': '.'}}).execute()
finally:
    nbformat.write(nb, sys.argv[1])
    print('ran in', time.time() - t)
EOF
python -m ipykernel install --user --name python3 >/dev/null 2>&1; python $TMPDIR/runnb.py $TMPDIR/out_dev.ipynb 10 2>&1 | tail -20
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
ran in 231.89016580581665
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('/tmp/claude/out_dev.ipynb' if False else __import__('os').environ['TMPDIR']+'/out_dev.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.get('outputs',[]):
        if o.output_type=='error': print('ERR', o.ename, o.evalue)
        if o.output_type=='stream':
            t=o.text
            if 'SHA256SUMS' in t: t=t[:400]
            print(t[:3500])
    print('=====')
EOF
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bz6x9pruq.txt

Preview (first 2KB):
=====
31 records of PhysioNet tpehgt 1.0.0 read in 9 s

=====
95 of 95 files match SHA256SUMS.txt; files in the list: 96
not read: ['journal.pone.0202125.pdf']
           file                                                           sha256  matches
        RECORDS a4760cfc17f77a529632ce1a1883587f126dfa5c7a64611352dd59b97d7a840d     True
     ANNOTATORS d6b9b44f95fa03052a0c56b6616cc6b1a05412d79f00ba07b298fe7b7a523b17     True
tpehgt_n001.hea 701c56bfd9d696e5
=====
Records per type: {'Preterm': 13, 'Term': 13, 'Non-pregnant': 5}
Channels: ['EHG1', 'EHG1_Butter-4-bi-0.08-5', 'EHG2', 'EHG2_Butter-4-bi-0.08-5', 'EHG3', 'EHG3_Butter-4-bi-0.08-5', 'TOCO', 'TOCO_Butter-4-bi-0.08-5']
Sampling rates: [20] Hz; record lengths 29.33 to 30.0 min
Gains (digital units per mV) by type: {'Non-pregnant': array([13107.]), 'Preterm': array([819.]), 'Term': array([819.])}
     record         type  fs  samples  minutes    gain units  rectime  gestation  contractions  dummies
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4cc6077-0468-40a8-8d88-55bbe8014dca/tool-results/bz6x9pruq.txt",
 "offset": 40
}
```

```
40	tpehgt_t006         Term  20    36000    30.00   819.0    mV     31.0       38.0             3        3
41	tpehgt_t007         Term  20    36000    30.00   819.0    mV     31.0       38.0             2        2
42	tpehgt_t008         Term  20    35999    30.00   819.0    mV     31.0       38.0             5        5
43	tpehgt_t009         Term  20    35999    30.00   819.0    mV     30.0       39.0             6        6
44	tpehgt_t010         Term  20    35999    30.00   819.0    mV     33.0       40.0             1        1
45	tpehgt_t011         Term  20    35999    30.00   819.0    mV     29.0       39.0         
46	=====
47	Correlation of our filtered signal with the stored one, by design order:
48	           r                                         sd_ratio                                        
49	       count    mean     std     min     50%     max    count    mean     std     min     50%     max
50	order                                                                                                
51	2      124.0  0.9928  0.0087  0.9397  0.9960  0.9994    124.0  0.9649  0.0113  0.9285  0.9655  0.9939
52	4      124.0  0.9967  0.0078  0.9450  0.9992  1.0000    124.0  0.9971  0.0080  0.9455  0.9995  1.0017
53	Records and signals where order 4 fits better (higher r): 124 of 124
54	
55	S2, correlation in the first, a middle and the last minute (median over records): [0.8305 0.9995 0.9679]
56	
57	=====
58	-300   -0.0037
59	-120   -0.0058
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev7.py <<'EOF'
import sys, pickle, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    g=r['gain'][0]
    for s in ['S2','S3','TOCO']:
        x=r['signal'][T.RAW_CHANNEL[s]].to_numpy()
        fb={b:T.bandpass(x,e) for b,e in T.BANDS.items()}
        for _,iv in r['intervals'].iterrows():
            row={'record':r['name'],'rectype':r['rectype'],'type':iv.type,'signal':s}
            for b in ['B1','B2','B3']:
                seg=fb[b][iv.start:iv.end]
                row['dig_'+b]=T.sample_entropy(seg*g,r_mode='abs')
                row['std_'+b]=T.sample_entropy(seg)
                row['sd_mv_'+b]=seg.std()
            rows.append(row)
d=pd.DataFrame(rows)
pickle.dump(d,open('se_dig.pkl','wb'))
print(d.groupby(['signal','rectype','type'])[[c for c in d.columns if c.startswith(('dig','std','sd_mv'))]].median().round(4).to_string())
EOF
python dev7.py
```

```
dig_B1  std_B1  sd_mv_B1  dig_B2  std_B2  sd_mv_B2  dig_B3  std_B3  sd_mv_B3
signal rectype      type                                                                                     
S2     Non-pregnant dummy        1.5041  0.4596    0.0016  1.9600  0.7678    0.0010  2.3768  0.7937    0.0010
       Preterm      contraction  0.6339  0.5536    0.0016  0.5843  0.7688    0.0008  0.4705  1.0106    0.0005
                    dummy        0.5118  0.5555    0.0011  0.4916  0.8165    0.0006  0.3994  1.0508    0.0004
       Term         contraction  0.7949  0.5301    0.0024  0.7224  0.7293    0.0014  0.7052  0.9339    0.0008
                    dummy        0.6064  0.5245    0.0015  0.5911  0.6967    0.0012  0.5496  0.9665    0.0008
S3     Non-pregnant dummy        1.7228  0.4979    0.0016  1.7918  0.6669    0.0016  1.9215  0.7661    0.0014
       Preterm      contraction  0.6368  0.5125    0.0017  0.6016  0.7460    0.0010  0.7565  0.7218    0.0013
                    dummy        0.5424  0.4738    0.0016  0.5630  0.6992    0.0010  0.6826  0.6875    0.0012
       Term         contraction  0.7176  0.4774    0.0022  0.7041  0.6832    0.0013  0.9067  0.6813    0.0019
                    dummy        0.5823  0.4474    0.0020  0.6079  0.6291    0.0014  0.8756  0.6773    0.0018
TOCO   Non-pregnant dummy        1.2304  0.6895    0.0003  1.7716  0.8810    0.0003  2.2024  1.0975    0.0003
       Preterm      contraction  0.3111  0.5065    0.0006  0.1744  0.8278    0.0003  0.1814  1.0965    0.0002
                    dummy        0.2864  0.5683    0.0004  0.1670  0.8596    0.0002  0.1793  1.1166    0.0002
       Term         contraction  0.3135  0.4445    0.0007  0.1836  0.8154    0.0003  0.1855  1.0935    0.0002
                    dummy        0.2990  0.5610    0.0005  0.1791  0.8586    0.0002  0.1733  1.0842    0.0002
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import wfdb, time, numpy as np, sys
sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
t=time.time(); r=wfdb.rdrecord('tpehg546',pn_dir='tpehgdb/1.0.1'); print('read',time.time()-t, r.sig_name, r.adc_gain, r.fs, r.sig_len, r.comments[:20])
x=r.p_signal[:,0]
for b,e in T.BANDS.items():
    y=T.bandpass(x,e); t=time.time(); s=T.sample_entropy(y); print(b,'SE std',s,time.time()-t)
    t=time.time(); s=T.sample_entropy(y*r.adc_gain[0],r_mode='abs'); print(b,'SE dig',s,time.time()-t)
EOF
```

```
Exit code 1
Thu Dec  3 02:24:32 UTC 2026
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/wfdb/io/_deprecation.py", line 59, in wrapped
    return function(*args, **kwargs)
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/wfdb/io/_coreio.py", line 70, in wrapped
    return function(*args, **kwargs)
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/wfdb/io/record.py", line 3641, in rdrecord
    return _read_record_with_channel_policy(
        record_name=record_name,
    ...<12 lines>...
        missing_channels="legacy",
    )
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/wfdb/io/record.py", line 3683, in _read_record_with_channel_policy
    return _rdrecord(
        record_name=record_name,
    ...<13 lines>...
        missing_channels=missing_channels,
    )
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://physionet.org/api/v1/project/published/ | python -c "
import json,sys; d=json.load(sys.stdin); print([ (x['slug'],x['version']) for x in d if 'tpehg' in x['slug']])"; curl -s https://physionet.org/files/tpehgdb/1.0.1/RECORDS | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL https://physionet.org/files/tpehgdb/1.0.1/RECORDS | head -3; curl -sL https://physionet.org/files/tpehgdb/1.0.1/SHA256SUMS.txt | head -5; curl -sL https://physionet.org/files/tpehgdb/1.0.1/SHA256SUMS.txt | wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import wfdb, time, numpy as np, sys
sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
t=time.time(); r=wfdb.rdrecord('tpehg546',pn_dir='tpehgdb/1.0.1/tpehgdb'); print('read',time.time()-t, r.sig_name, r.adc_gain, r.fs, r.sig_len, r.comments[:20])
x=r.p_signal[:,0]
for b,e in T.BANDS.items():
    y=T.bandpass(x,e); t=time.time(); s=T.sample_entropy(y); print(b,'SE std',s,time.time()-t)
    t=time.time(); s=T.sample_entropy(y*r.adc_gain[0],r_mode='abs'); print(b,'SE dig',s,time.time()-t)
EOF
```

```
read 0.49710822105407715 ['1', '1_DOCFILT-4-0.08-4', '1_DOCFILT-4-0.3-3', '1_DOCFILT-4-0.3-4', '2', '2_DOCFILT-4-0.08-4', '2_DOCFILT-4-0.3-3', '2_DOCFILT-4-0.3-4', '3', '3_DOCFILT-4-0.08-4', '3_DOCFILT-4-0.3-3', '3_DOCFILT-4-0.3-4'] [13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0, 13107.0] 20 35260 ['Comments:', 'RecID 546', 'Gestation 31', 'Rectime 23.1', 'Age 31', 'Parity 0', 'Abortions 1', 'Weight 58', 'Hypertension no', 'Diabetes no', 'Placental_position end', 'Bleeding_first_trimester yes', 'Bleeding_second_trimester no', 'Funneling negative', 'Smoker no']
B0 SE std 0.26711627346019984 2.1787192821502686
B0 SE dig 1.2288150391205217 0.12609195709228516
B1 SE std 0.16869886860468808 8.90677523612976
B1 SE dig 1.8449379990379313 0.20740437507629395
B2 SE std 0.17702753334916388 5.2713463306427
B2 SE dig 2.516725582496392 0.25510430335998535
B3 SE std 0.20160562260772058 4.758860349655151
B3 SE dig 2.835639688400815 0.2614247798919678
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/jager-2018 && python - <<'EOF'
s=open('tpehgt.py').read()
s=s.replace('''  the first N - m positions (Richman and Moorman), a standard choice. `R_MODE` "std" is reading
  O1(a), r = 0.15 times the standard deviation of the segment, the usual convention of the
  method the paper cites; "abs" is O1(b), r = 0.15 in the signal's units (mV).''','''  the first N - m positions (Richman and Moorman), a standard choice. `r_mode` "std" is reading
  O1(a), r = 0.15 times the standard deviation of the segment, the usual convention; "abs" is
  O1(b), r = 0.15 in the signal's physical units (mV); "digital" is O1(b) in the units the
  values are stored in, r = 0.15 analog-to-digital units, i.e. 0.15 / gain mV, where the gain
  is 819 per mV in the records of pregnant women and 13107 per mV in those of non-pregnant women.''')
s=s.replace('''def interval_features(rec: dict, order: int = FILTER_ORDER, nfft: str = "n",
                      r_modes=("std", "abs"), stored_r03: bool = False) -> pd.DataFrame:
    """One row per interval and signal: SE (both O1 readings), MF, PA and peak frequency."""''','''SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig"}


def interval_features(rec: dict, order: int = FILTER_ORDER, nfft: str = "n",
                      r_modes=("std", "abs", "digital"), stored_r03: bool = False) -> pd.DataFrame:
    """One row per interval and signal: SE (the O1 readings), MF, PA and peak frequency."""''')
s=s.replace('''                for rm in r_modes:
                    key = f"SE_{b}" if rm == "std" else f"SEabs_{b}"
                    row[key] = sample_entropy(filt[s][b][a:e], r_mode=rm) if rm else np.nan''','''                gain = rec["gain"][list(rec["signal"].columns).index(RAW_CHANNEL[s])]
                for rm in r_modes:
                    seg = filt[s][b][a:e]
                    row[f"{SE_PREFIX[rm]}_{b}"] = (sample_entropy(seg * gain, r_mode="abs")
                                                   if rm == "digital" else sample_entropy(seg, r_mode=rm))''')
s=s.replace('''    sel = (f >= band[0]) & (f <= band[1])''','''    sel = (f >= band[0]) & (f <= band[1])''')
s+='''

def selection_job(args) -> dict:
    """One task of `sfs_aggregate`, for a process pool: (X, y, names, seed)."""
    X, y, names, seed = args
    return sfs_aggregate(X, y, names, np.random.default_rng(seed))
'''
open('tpehgt.py','w').write(s)
EOF
grep -n "SE_PREFIX\|digital" tpehgt.py | head
```

```
18:  band-pass digital Butterworth filters ... applied bi-directionally", one for 0.08 to 5.0 Hz
27:  O1(b), r = 0.15 in the signal's physical units (mV); "digital" is O1(b) in the units the
28:  values are stored in, r = 0.15 analog-to-digital units, i.e. 0.15 / gain mV, where the gain
215:SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig"}
219:                      r_modes=("std", "abs", "digital"), stored_r03: bool = False) -> pd.DataFrame:
238:                    row[f"{SE_PREFIX[rm]}_{b}"] = (sample_entropy(seg * gain, r_mode="abs")
239:                                                   if rm == "digital" else sample_entropy(seg, r_mode=rm))
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (s.count(a), a[:80])
    s=s.replace(a,b)
# features: readings
rep('''print(feat.describe().T[["min", "50%", "max"]].round(4).to_string())
\'\'\')''','''print(feat.describe().T[["min", "50%", "max"]].round(4).to_string())
# The feature table under the digital-units reading of O1: the same, with SE from SEdig.
feat_dig = feat.copy()
for b in T.BANDS:
    feat_dig[f"SE_{b}"] = feat[f"SEdig_{b}"]
READINGS = {"O1 a, r = 0.15 SD": feat, "O1 b, r = 0.15 digital units": feat_dig}
\'\'\')''')
rep('''With r = 0.15 in the signal's units (O1 b, mV) every template matches every other, since the
band-limited signals are far smaller than 0.15 mV, and the sample entropy is 0 for every interval
(`SEabs_*` above). That reading carries no information, so the sample entropies below use O1 a,
0.15 times the standard deviation of the segment; this is recorded as an assumption.''','''Three readings of the tolerance r = 0.15 (O1) are computed. With r = 0.15 in the physical
units (mV) every template matches every other, since the band-limited signals are far smaller
than 0.15 mV, and the sample entropy is 0 for every interval (`SEabs_*` above); that reading
carries no information and is shown only for Fig 16. With r = 0.15 in the units the values are
stored in (`SEdig_*`), the tolerance is 0.15/819 mV in the records of pregnant women and
0.15/13107 mV in those of non-pregnant women, 16 times smaller. The claims that use sample
entropy are run under O1 a (0.15 times the standard deviation, `SE_*`) and under the
digital-units reading, and the outcome rests on O1 a as an assumption (see the summary).''')
# fig16 readings
rep('''for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV")]:''',
    '''for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV"),
                   ("SEdig_B1", "O1 b, r = 0.15 digital units")]:''')
rep('''    print(m.round(3).to_string(), "\\\\n")
\'\'\', ["claim:fig16-se-b1-toco"])''','''    print(m.round(3).to_string(), "\\\\n")
print("SD of the B1 segments (mV), median per group and signal, the amplitude the digital tolerance is compared with:")
F["sd_B1"] = [np.nan] * len(F)
sd = []
for r in recs:
    for s in T.SIGNALS:
        y = T.bandpass(r["signal"][T.RAW_CHANNEL[s]].to_numpy(), T.BANDS["B1"])
        for _, iv in r["intervals"].iterrows():
            sd.append({"record": r["name"], "start": iv.start, "signal": s, "sd_B1": np.std(y[iv.start:iv.end])})
sd = F.drop(columns="sd_B1").merge(pd.DataFrame(sd), on=["record", "start", "signal"])
print((sd.groupby(["g", "signal"]).sd_B1.median().unstack()[T.SIGNALS] * 1000).round(2).to_string(), "(uV)")
\'\'\', ["claim:fig16-se-b1-toco"])''')
# task with F
rep('''def task(types, sigs, pos, neg, cols=T.FEATURES):
    """Feature matrix of one classification task; pos and neg are lists of groups."""
    F = feat[feat.type.isin(types)]''','''def task(types, sigs, pos, neg, cols=T.FEATURES, F=None):
    """Feature matrix of one classification task; pos and neg are lists of groups."""
    F = feat if F is None else F
    F = F[F.type.isin(types)]''')
# table2 both readings
rep('''rank_rows = []
for off in OFFSETS:
    for ty in ("contraction", "dummy"):
        for sigs in (["S2", "S3"], ["S2", "TOCO"]):
            X, y, names_ = task([ty], sigs, PRETERM, TERM)''','''rank_rows = []
for reading, FR in READINGS.items():
  for off in OFFSETS:
    for ty in ("contraction", "dummy"):
        for sigs in (["S2", "S3"], ["S2", "TOCO"]):
            X, y, names_ = task([ty], sigs, PRETERM, TERM, F=FR)''')
rep('''            rank_rows.append({"offset": off, "type": ty, "signals": "+".join(sigs), "top 5": top,
                              "top 3 all PA": all("PA" in t for t in top[:3]), "top 1 PA": "PA" in top[0]})
            if off == 0:
                print(ty, "+".join(sigs), "(seed offset 0):", ", ".join(f"{k} {v:.3f}" for k, v in cbv.head(6).items()))
rk = pd.DataFrame(rank_rows)
print()
print(rk[rk.offset == 0][["type", "signals", "top 3 all PA", "top 1 PA"]].to_string(index=False))
print("\\\\nrankings with the top three all PA, per seed offset:", rk.groupby("offset")["top 3 all PA"].sum().to_dict())
print("rankings with a PA feature first, per seed offset:", rk.groupby("offset")["top 1 PA"].sum().to_dict())
print("S2 PA_B2 first:", rk.assign(f=rk["top 5"].str[0] == "S2 PA_B2").groupby("offset").f.sum().to_dict())''','''            rank_rows.append({"reading": reading, "offset": off, "type": ty, "signals": "+".join(sigs), "top 5": top,
                              "top 3 all PA": all("PA" in t for t in top[:3]), "top 1 PA": "PA" in top[0]})
            if off == 0:
                print(reading, "|", ty, "+".join(sigs), "(seed offset 0):",
                      ", ".join(f"{k} {v:.3f}" for k, v in cbv.head(6).items()))
rk = pd.DataFrame(rank_rows)
print()
print(rk[rk.offset == 0][["reading", "type", "signals", "top 3 all PA", "top 1 PA"]].to_string(index=False))
print("\\\\nrankings with the top three all PA, per reading and seed offset:")
print(rk.groupby(["reading", "offset"])["top 3 all PA"].sum().unstack().to_string())
print("rankings with a PA feature first:")
print(rk.groupby(["reading", "offset"])["top 1 PA"].sum().unstack().to_string())
print("S2 PA_B2 first:")
print(rk.assign(f=rk["top 5"].str[0] == "S2 PA_B2").groupby(["reading", "offset"]).f.sum().unstack().to_string())''')
# task_data / balanced with F
rep('''def task_data(tname, ty, sigs):
    if tname == "pt":
        return task([ty], sigs, PRETERM, TERM)
    if tname == "ln":
        return task([ty], sigs, LABOR, NONLABOR)
    # non-pregnant dummy (positive) against preterm or term intervals of one type
    other = PRETERM if tname == "np-p" else TERM
    F = feat[(feat.rectype == "Non-pregnant") | (feat.type == ty)]''','''def task_data(tname, ty, sigs, FR):
    if tname == "pt":
        return task([ty], sigs, PRETERM, TERM, F=FR)
    if tname == "ln":
        return task([ty], sigs, LABOR, NONLABOR, F=FR)
    # non-pregnant dummy (positive) against preterm or term intervals of one type
    other = PRETERM if tname == "np-p" else TERM
    F = FR[(FR.rectype == "Non-pregnant") | (FR.type == ty)]''')
rep('''def balanced(tname, ty, sigs, claim, off):
    X, y, names_ = task_data(tname, ty, sigs.split("+"))''','''def balanced(tname, ty, sigs, claim, off, reading):
    X, y, names_ = task_data(tname, ty, sigs.split("+"), READINGS[reading])''')
rep('''t_sel = time.time()
SELECTION = {}
for claim, keys in [("table4-s2-se-b2-most-selected", list(T4)), ("table6-nonpregnant-one-toco-feature", list(T6))]:
    for off in OFFSETS:
        for key in keys:
            Xb, yb, names_ = balanced(*key, claim, off)
            res = T.sfs_aggregate(Xb, yb, names_, np.random.default_rng(seed_of(claim, off) + 1))
            SELECTION[(off,) + key] = {**res, "n_pos": int((yb == 1).sum()), "n_neg": int((yb == 0).sum())}
print(f"selection: {len(SELECTION)} runs of 200 SFS each in {time.time() - t_sel:.0f} s")''','''from concurrent.futures import ProcessPoolExecutor

t_sel = time.time()
jobs, meta = [], []
for reading in READINGS:
    for claim, keys in [("table4-s2-se-b2-most-selected", list(T4)), ("table6-nonpregnant-one-toco-feature", list(T6))]:
        for off in OFFSETS:
            for key in keys:
                Xb, yb, names_ = balanced(*key, claim, off, reading)
                jobs.append((Xb, yb, names_, seed_of(claim, off) + 1))
                meta.append(((reading, off) + key, int((yb == 1).sum()), int((yb == 0).sum())))
with ProcessPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(T.selection_job, jobs))
SELECTION = {k: {**res, "n_pos": p, "n_neg": n} for (k, p, n), res in zip(meta, results)}
print(f"selection: {len(SELECTION)} tasks of 200 SFS runs each in {time.time() - t_sel:.0f} s")''')
open('build_nb.py','w').write(s)
EOF
grep -n "SELECTION\[" build_nb.py
```

```
854:    sel_lists = {k[1:]: SELECTION[k]["selected"] for k in SELECTION if k[0] == off and k[1] in ("pt", "ln")}
867:            r = SELECTION[(0,) + k]
885:        r = SELECTION[(off,) + key]
898:c = SELECTION[(0, "np-p", "contraction", "S2+TOCO")]
913:                                    ("(b) selection rerun", SELECTION[(off,) + key]["selected"])]:
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && grep -n "^section\|^code\|^result\|^md" build_nb.py | awk -F: '$1>840'
```

```
848:section("table4-s2-se-b2-most-selected", "Across the four preterm/term and labor/nonlabor tasks with two signal "
851:code('''
873:result("table4-s2-se-b2-most-selected")
875:section("table6-nonpregnant-one-toco-feature", "To separate non-pregnant dummy intervals from pregnant intervals, few "
879:code('''
902:result("table6-nonpregnant-one-toco-feature")
905:code('''
921:section("table5ab-preterm-term-classification", "With features chosen by selection, preterm and term intervals are "
924:code('''
953:result("table5ab-preterm-term-classification")
955:section("table5cd-labor-nonlabor-classification", "Labor and nonlabor intervals are classified with CA 88.82% "
957:code('''
965:result("table5cd-labor-nonlabor-classification")
967:section("table7-nonpregnant-classification", "Non-pregnant dummy intervals are separated from preterm and term "
970:code('''
981:result("table7-nonpregnant-classification")
983:md(open("/tmp/claude/tpehgdb.md").read())
985:md(open("/tmp/claude/summary.md").read())
986:code('''
Shell cwd was reset to
```

**Agent**

Now rewriting the selection and classification sections to run under both O1 readings.

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
lines=open('build_nb.py').read().split('\n')
head='\n'.join(lines[:847]); tail='\n'.join(lines[982:])
mid = r'''
section("table4-s2-se-b2-most-selected", "Across the four preterm/term and labor/nonlabor tasks with two signal "
        "variants, the most frequently and highest selected feature is the sample entropy of S2 in B2 (three times "
        "first, twice second).")
code(\'\'\'
summ = []
for reading in READINGS:
    for off in OFFSETS:
        sel_lists = {k[2:]: v["selected"] for k, v in SELECTION.items()
                     if k[0] == reading and k[1] == off and k[2] in ("pt", "ln")}
        counts = pd.Series([f for v in sel_lists.values() for f in v]).value_counts()
        top2 = pd.Series([f for v in sel_lists.values() for f in v[:2]]).value_counts()
        s2se = sum("S2 SE_B2" in v for v in sel_lists.values())
        s2se_top2 = sum("S2 SE_B2" in v[:2] for v in sel_lists.values())
        others = top2.drop("S2 SE_B2", errors="ignore")
        summ.append({"reading": reading, "offset": off, "S2 SE_B2 selected (of 8)": s2se,
                     "S2 SE_B2 first or second": s2se_top2,
                     "other most often 1st/2nd": f"{others.index[0]} {others.iloc[0]}" if len(others) else "",
                     "most often selected": f"{counts.index[0]} {counts.iloc[0]}",
                     "S2 SE_B2 most often selected": counts.get("S2 SE_B2", 0) == counts.max(),
                     "reproduced": bool(s2se >= 6 and s2se_top2 >= 4 and (others.max() if len(others) else 0) <= s2se_top2)})
        if off == 0:
            print(reading, "(seed offset 0)")
            for k, v in sel_lists.items():
                r = SELECTION[(reading, 0) + k]
                print(" ", k, f"{r['n_pos']}/{r['n_neg']}", f"n={r['n']}", v, f"holdout MCE {r['test_mce']:.3f}")
            print()
print("paper (Table 4):")
for k in T4:
    print(" ", k, len(PAPER_SUBSETS[k]), PAPER_SUBSETS[k])
print()
print(pd.DataFrame(summ).to_string(index=False))
\'\'\', ["claim:table4-s2-se-b2-most-selected"])
result("table4-s2-se-b2-most-selected")

section("table6-nonpregnant-one-toco-feature", "To separate non-pregnant dummy intervals from pregnant intervals, few "
        "features are selected, with sample entropies among them in every task; with S2 and TOCO a single feature, "
        "the TOCO sample entropy in B2 or B3, is selected in every task; with S2 and S3 more features are needed "
        "against preterm (6 contraction, 3 dummy) than against term (5, 2).")
code(\'\'\'
exp6 = {("np-p", "contraction"): 6, ("np-p", "dummy"): 3, ("np-t", "contraction"): 5, ("np-t", "dummy"): 2}
summ = []
for reading in READINGS:
    for off in OFFSETS:
        toco_ok, counts_ok, se_every, cnt = 0, 0, 0, []
        for key in T6:
            r = SELECTION[(reading, off) + key]
            se_every += any("SE" in f for f in r["selected"])
            if key[2] == "S2+TOCO":
                toco_ok += r["n"] == 1 and r["selected"][0] in ("TOCO SE_B2", "TOCO SE_B3")
            else:
                counts_ok += abs(r["n"] - exp6[key[:2]]) <= 1
                cnt.append(r["n"])
            if off == 0:
                print(reading, key, f"{r['n_pos']}/{r['n_neg']}", f"n={r['n']}", r["selected"],
                      f"holdout MCE {r['test_mce']:.3f}", "| paper:", PAPER_SUBSETS[key])
        summ.append({"reading": reading, "offset": off, "S2+TOCO single TOCO SE_B2/B3 (of 4)": toco_ok,
                     "S2+S3 counts (exp 6, 3, 5, 2)": cnt, "within 1 (of 4)": counts_ok,
                     "tasks with an SE selected (of 8)": se_every})
    print()
print(pd.DataFrame(summ).to_string(index=False))
for reading in READINGS:
    c = SELECTION[(reading, 0, "np-p", "contraction", "S2+TOCO")]
    print(f"\\n{reading}, np-p contraction S2+TOCO (seed offset 0): selection counts over 200 runs",
          dict(list(c["freq"].items())[:4]), "; mean CV MCE for 1 to 4 features", np.round(c["mean_curve"][:4], 4))
\'\'\', ["claim:table6-nonpregnant-one-toco-feature"])
result("table6-nonpregnant-one-toco-feature")

code(\'\'\'
def classify(claim, tasks, sel_claim):
    rows = []
    for reading in READINGS:
        for off in OFFSETS:
            rng = np.random.default_rng(seed_of(claim, off))
            for key in tasks:
                Xb, yb, names_ = balanced(*key, sel_claim, off, reading)
                for sub, subset in [("(a) paper's subset", PAPER_SUBSETS[key]),
                                    ("(b) selection rerun", SELECTION[(reading, off) + key]["selected"])]:
                    cols = [names_.index(f) for f in subset]
                    r = T.cv_qda(Xb[:, cols], yb, rng)
                    rows.append({"reading": reading, "offset": off, "task": key[0], "type": key[1],
                                 "signals": key[2], "features from": sub, "features": len(cols), **r})
    return pd.DataFrame(rows)
\'\'\')

section("table5ab-preterm-term-classification", "With features chosen by selection, preterm and term intervals are "
        "classified with CA 88.68% (contraction) and 88.79% (dummy) using S2 and S3, and 90.57% and 91.51% using S2 "
        "and TOCO; dummy intervals give higher accuracy than contraction intervals in both variants.")
code(\'\'\'
exp5 = {("pt", "contraction", "S2+S3"): (88.68, 94.04), ("pt", "dummy", "S2+S3"): (88.79, 95.85),
        ("pt", "contraction", "S2+TOCO"): (90.57, 95.65), ("pt", "dummy", "S2+TOCO"): (91.51, 95.56),
        ("ln", "contraction", "S2+S3"): (88.82, 87.79), ("ln", "dummy", "S2+S3"): (93.42, 95.02),
        ("ln", "contraction", "S2+TOCO"): (92.11, 96.14), ("ln", "dummy", "S2+TOCO"): (92.11, 94.61)}


def judge5(df, tname):
    out = []
    for (reading, off, sub), g in df[df.task == tname].groupby(["reading", "offset", "features from"]):
        z = g.set_index(["task", "type", "signals"])
        within = 0
        for key, (ca, auc) in exp5.items():
            if key[0] != tname:
                continue
            within += (abs(z.loc[key, "CA"] - ca) <= 0.1 * ca) + (abs(z.loc[key, "AUC_pooled"] - auc) <= 0.1 * auc)
        d = {s: z.loc[(tname, "dummy", s), "CA"] - z.loc[(tname, "contraction", s), "CA"] for s in ("S2+S3", "S2+TOCO")}
        out.append({"reading": reading, "offset": off, "features from": sub, "values within (of 8)": within,
                    "dummy - contraction CA, S2+S3": round(d["S2+S3"], 2),
                    "dummy - contraction CA, S2+TOCO": round(d["S2+TOCO"], 2)})
    return pd.DataFrame(out)


def show5(df):
    show = df[df.offset == 0].copy()
    show["expected CA/AUC"] = [exp5[(r.task, r.type, r.signals)] for r in show.itertuples()]
    print(show.drop(columns="offset").round(2).to_string(index=False))

c5ab = classify("table5ab-preterm-term-classification", [k for k in T4 if k[0] == "pt"], "table4-s2-se-b2-most-selected")
show5(c5ab)
print()
print(judge5(c5ab, "pt").to_string(index=False))
\'\'\', ["claim:table5ab-preterm-term-classification"])
result("table5ab-preterm-term-classification")

section("table5cd-labor-nonlabor-classification", "Labor and nonlabor intervals are classified with CA 88.82% "
        "(contraction) and 93.42% (dummy) using S2 and S3, and 92.11% for both interval types using S2 and TOCO.")
code(\'\'\'
c5cd = classify("table5cd-labor-nonlabor-classification", [k for k in T4 if k[0] == "ln"], "table4-s2-se-b2-most-selected")
show5(c5cd)
print()
print(judge5(c5cd, "ln").to_string(index=False))
\'\'\', ["claim:table5cd-labor-nonlabor-classification"])
result("table5cd-labor-nonlabor-classification")

section("table7-nonpregnant-classification", "Non-pregnant dummy intervals are separated from preterm and term "
        "contraction and dummy intervals with CA of 100% in every task except non-pregnant against preterm "
        "contraction intervals with S2 and S3 (CA 99.06%, AUC 99.78%).")
code(\'\'\'
c7 = classify("table7-nonpregnant-classification", list(T6), "table6-nonpregnant-one-toco-feature")
print(c7[c7.offset == 0].drop(columns="offset").round(2).to_string(index=False))
j7 = c7.groupby(["reading", "offset", "features from"]).agg(
    at_least_98=("CA", lambda v: int((v >= 98).sum())), lowest_CA=("CA", "min")).reset_index()
print()
print(j7.round(2).to_string(index=False))
k = c7[(c7.task == "np-p") & (c7.type == "contraction") & (c7.signals == "S2+S3")]
print("\\nnon-pregnant against preterm contraction, S2+S3 (exp CA 99.06, AUC 99.78):")
print(k[["reading", "offset", "features from", "CA", "AUC_pooled", "AUC_fold"]].round(2).to_string(index=False))
\'\'\', ["claim:table7-nonpregnant-classification"])
result("table7-nonpregnant-classification")
'''
open('build_nb.py','w').write(head+'\n'+mid+'\n'+tail)
EOF
grep -n 'tpehgdb.md' build_nb.py
```

```
997:md(open("/tmp/claude/tpehgdb.md").read())
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
cell = r'''
section("tpehgdb-pa-top-ranked, tpehgdb-se-most-selected, tpehgdb-table10-classification, tpehgdb-outperforms",
        "The four claims on the Term-Preterm EHG Database (PhysioNet tpehgdb), which the paper analyses on whole "
        "30-min records.")
code(\'\'\'
import fsspec
import hashlib
import wfdb

DB_URL = "https://physionet.org/files/tpehgdb/1.0.1/"
with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
    raw = f.read()
db_sums = dict(reversed(l.split(None, 1)) for l in raw.decode().splitlines() if l.strip())
db_sums = {k.strip(): v for k, v in db_sums.items()}
with fsspec.open(DB_URL + "RECORDS", "rb") as f:
    db_records = f.read().decode().split()
print("tpehgdb 1.0.1: SHA256SUMS.txt sha256", hashlib.sha256(raw).hexdigest(), ";", len(db_records), "records")
for ext in ("hea", "dat"):
    with fsspec.open(DB_URL + f"tpehgdb/tpehg546.{ext}", "rb", block_size=2**20) as f:
        h = hashlib.sha256(f.read()).hexdigest()
    print(f"tpehg546.{ext}", h, "matches:", h == db_sums[f"tpehgdb/tpehg546.{ext}"])
rec = wfdb.rdrecord("tpehg546", pn_dir="tpehgdb/1.0.1/tpehgdb")
print("signals", rec.sig_name, "fs", rec.fs, "samples", rec.sig_len)
x = rec.p_signal[:, 0]
t0 = time.time()
se_std = [T.sample_entropy(T.bandpass(x, e)) for e in T.BANDS.values()]
t_std = time.time() - t0
t0 = time.time()
se_dig = [T.sample_entropy(T.bandpass(x, e) * rec.adc_gain[0], r_mode="abs") for e in T.BANDS.values()]
t_dig = time.time() - t0
n_signals = len(db_records) * 3
print(f"one whole signal, SE in B0 to B3: O1 a {t_std:.1f} s, digital-units reading {t_dig:.1f} s")
print(f"estimate for {n_signals} signals (300 records x S1, S2, S3), one process: O1 a {n_signals * t_std / 3600:.1f} h, "
      f"digital units {n_signals * t_dig / 60:.0f} min; with three processes O1 a {n_signals * t_std / 3600 / 3:.1f} h")
\'\'\', ["claim:tpehgdb-pa-top-ranked", "claim:tpehgdb-se-most-selected", "claim:tpehgdb-table10-classification",
       "claim:tpehgdb-outperforms"])
'''
s=s.replace('md(open("/tmp/claude/tpehgdb.md").read())', cell+'\nmd(open("/tmp/claude/tpehgdb.md").read())')
open('build_nb.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/jager-2018 && python $TMPDIR/runnb.py $TMPDIR/out_dev.ipynb 4 2>&1 | grep -v WARN | tail -5; date -u
```

```
File "/tmp/claude/build_nb.py", line 852
    code(\'\'\'
          ^
SyntaxError: unexpected character after line continuation character
Thu Dec  3 02:26:59 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
s=s.replace("\\'\\'\\'","'''")
open('build_nb.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/jager-2018 && python $TMPDIR/runnb.py $TMPDIR/out_dev.ipynb 4 2>&1 | grep -v WARN | tail -5; date -u
```

```
95 cells
[32m--> [39m[32m186[39m [38;5;28;01mraise[39;00m [38;5;167;01mValueError[39;00m(msg_err)

[31mValueError[39m: Input X contains NaN.
SMOTE does not accept missing values encoded as NaN natively. For supervised learning, you might want to consider sklearn.ensemble.HistGradientBoostingClassifier and Regressor which accept missing values encoded as NaNs natively. Alternatively, it is possible to preprocess the data, for instance by using an imputer transformer in a pipeline or drop samples with missing values. See https://scikit-learn.org/stable/modules/impute.html You can find a list of all estimators that handle NaN values at the following page: https://scikit-learn.org/stable/modules/impute.html#estimators-that-handle-nan-values

Thu Dec  3 02:29:48 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/out_dev.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'feat_dig = feat.copy()' in c.source:
        for o in c.outputs:
            if o.output_type=='stream': print(o.text[:3000])
EOF
```

```
features of 253 intervals x 4 signals in 92 s
missing values per column: {'SEdig_B0': 99, 'SEdig_B1': 85, 'SEdig_B2': 125, 'SEdig_B3': 143}
                min         50%         max
start      338.0000  16613.0000  34838.0000
end       1500.0000  17902.0000  35775.0000
MF_B0        0.1238      0.2337      0.6489
PA_B0        0.0959      1.0000      1.0000
peakf_B0     0.0889      0.1697      0.9511
SE_B0        0.0259      0.2978      0.3873
SEabs_B0    -0.0000     -0.0000      0.0055
SEdig_B0     0.1845      0.4864      2.0794
MF_B1        1.0622      1.3924      2.0732
PA_B1        0.0018      0.0407      1.0000
peakf_B1     1.0000      1.3509      2.1951
SE_B1        0.0592      0.5005      0.8374
SEabs_B1    -0.0000     -0.0000      0.0038
SEdig_B1     0.1975      0.5991      3.1355
MF_B2        2.3686      2.8071      3.4723
PA_B2        0.0001      0.0133      0.8024
peakf_B2     2.2000      2.7993      3.4998
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
a='''feat_dig = feat.copy()
for b in T.BANDS:
    feat_dig[f"SE_{b}"] = feat[f"SEdig_{b}"]'''
b='''# Where no template pair of length m + 1 matches, sample entropy is undefined (infinite); it is set
# here to its largest finite value, ln(K (K - 1) / 2) for K = N - m templates, a standard choice.
feat_dig = feat.copy()
K = (feat.end - feat.start) - T.SE_M
for b in T.BANDS:
    feat_dig[f"SE_{b}"] = feat[f"SEdig_{b}"].fillna(np.log(K * (K - 1) / 2))
undefined = feat.assign(g=feat.rectype + " " + feat.type)
print("\\nundefined SE under the digital-units reading (intervals), by group and signal:")
print(undefined.groupby(["g", "signal"])[[f"SEdig_{b}" for b in T.BANDS]].agg(lambda v: int(v.isna().sum())).to_string())'''
assert a in s; s=s.replace(a,b)
open('build_nb.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/jager-2018 && python $TMPDIR/runnb.py $TMPDIR/out_dev.ipynb 4 2>&1 | grep -v WARN | tail -5; date -u
```

```
95 cells
[31m    [39m[31mprint("[39m
          ^
[31mSyntaxError[39m[31m:[39m unterminated string literal (detected at line 24)


Thu Dec  3 02:30:47 UTC 2026
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
s=s.replace('print("\\nundefined SE','print("\\\\nundefined SE')
open('build_nb.py','w').write(s)
EOF
grep -n 'undefined SE' build_nb.py; . $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/jager-2018 && python $TMPDIR/runnb.py $TMPDIR/out_dev.ipynb 4 2>&1 | grep -v WARN | tail -5; date -u
```

```
262:print("\\nundefined SE under the digital-units reading (intervals), by group and signal:")
95 cells
ran in 358.1726520061493
Thu Dec  3 02:36:50 UTC 2026
```

**Agent**

The notebook runs cleanly with a reduced selection (6 min). Now running it in full: 200 selection runs per task, both O1 readings, five seeds. Estimated at about 13 min.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python $TMPDIR/runnb.py $TMPDIR/out_full.ipynb 2>&1 | grep -v WARN | tail -3; date -u
```

```
ran in 961.763072013855
Thu Dec  3 02:52:57 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > full_out.txt
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/out_full.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('##### cell',i,tags)
    for o in c.get('outputs',[]):
        if o.output_type=='error': print('ERR', o.ename, o.evalue)
        if o.output_type=='stream':
            t=o.text
            if 'SHA256SUMS' in t and 'matches' in t: t=t[:300]
            print(t)
EOF
grep -n "#####" full_out.txt | head -60
```

```
1:##### cell 1 []
4:##### cell 3 ['sanity']
10:##### cell 4 ['sanity']
59:##### cell 6 ['sanity']
70:##### cell 8 ['sanity']
81:##### cell 10 ['sanity']
84:##### cell 13 ['finding-nonpregnant-intervals-copied']
91:##### cell 16 []
146:##### cell 19 ['claim:tpehgt-composition']
176:##### cell 22 ['claim:labor-split-counts']
197:##### cell 26 ['claim:fig5-6-example-spectrograms']
210:##### cell 27 ['claim:fig5-6-example-spectrograms']
213:##### cell 30 ['claim:fig7-b1-peak-frequency']
237:##### cell 33 ['claim:harmonics-b2-b3']
248:##### cell 36 ['claim:table1-contraction-pa-b1']
263:##### cell 39 ['claim:table1-dummy-pa-b1']
278:##### cell 41 ['claim:table1-dummy-pa-b1']
281:##### cell 43 ['claim:table1-ratio-toco-s2']
302:##### cell 46 ['claim:fig13-dummy-above-contraction']
316:##### cell 49 ['claim:fig13-s1-strongest-dummy']
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/full_out.txt",
 "offset": 91,
 "limit": 60
}
```

```
91	##### cell 16 []
92	features of 253 intervals x 4 signals in 92 s
93	missing values per column: {'SEdig_B0': 99, 'SEdig_B1': 85, 'SEdig_B2': 125, 'SEdig_B3': 143}
94	                min         50%         max
95	start      338.0000  16613.0000  34838.0000
96	end       1500.0000  17902.0000  35775.0000
97	MF_B0        0.1238      0.2337      0.6489
98	PA_B0        0.0959      1.0000      1.0000
99	peakf_B0     0.0889      0.1697      0.9511
100	SE_B0        0.0259      0.2978      0.3873
101	SEabs_B0    -0.0000     -0.0000      0.0055
102	SEdig_B0     0.1845      0.4864      2.0794
103	MF_B1        1.0622      1.3924      2.0732
104	PA_B1        0.0018      0.0407      1.0000
105	peakf_B1     1.0000      1.3509      2.1951
106	SE_B1        0.0592      0.5005      0.8374
107	SEabs_B1    -0.0000     -0.0000      0.0038
108	SEdig_B1     0.1975      0.5991      3.1355
109	MF_B2        2.3686      2.8071      3.4723
110	PA_B2        0.0001      0.0133      0.8024
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/full_out.txt",
 "offset": 401,
 "limit": 380
}
```

```
401	##### cell 64 ['claim:fig16-se-b1-toco']
402	O1 a, r = 0.15 SD: (i) True, (ii) True, (iii) per pregnant group {'preterm contraction': False, 'preterm dummy': False, 'term contraction': True, 'term dummy': False}
403	signal                  S1     S2     S3   TOCO
404	g                                              
405	non-pregnant dummy   0.453  0.460  0.498  0.689
406	preterm contraction  0.483  0.554  0.512  0.506
407	preterm dummy        0.440  0.555  0.474  0.568
408	term contraction     0.480  0.530  0.477  0.445
409	term dummy           0.399  0.525  0.447  0.561 
410	
411	O1 b, r = 0.15 mV: (i) False, (ii) False, (iii) per pregnant group {'preterm contraction': False, 'preterm dummy': False, 'term contraction': False, 'term dummy': False}
412	signal                S1   S2   S3  TOCO
413	g                                       
414	non-pregnant dummy  -0.0 -0.0 -0.0  -0.0
415	preterm contraction -0.0 -0.0 -0.0  -0.0
416	preterm dummy       -0.0 -0.0 -0.0  -0.0
417	term contraction    -0.0 -0.0 -0.0  -0.0
418	term dummy          -0.0 -0.0 -0.0  -0.0 
419	
420	O1 b, r = 0.15 digital units: (i) False, (ii) True, (iii) per pregnant group {'preterm contraction': True, 'preterm dummy': True, 'term contraction': True, 'term dummy': True}
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/jager-2018/tpehgt.py <<'EOF'


# ---------------------------------------------------------------- the TPEHG DB (PhysioNet tpehgdb)
# Paper, Methods, "Term-Preterm EHG Database": 300 three-signal 30-min records, 162 early (about the
# 23rd week; 19 preterm) and 138 later (about the 31st week; 19 preterm). The records hold no TOCO
# and no intervals, so the features are computed on the entire signals (M4).

DB_SLUG, DB_VERSION = "tpehgdb", "1.0.1"
DB_URL = f"https://physionet.org/files/{DB_SLUG}/{DB_VERSION}/"
DB_PN_DIR = f"{DB_SLUG}/{DB_VERSION}/tpehgdb"
DB_SIGNALS = {"S1": "1", "S2": "2", "S3": "3"}


def db_checksums() -> tuple[str, dict[str, str]]:
    with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
        data = f.read()
    sums = {}
    for line in data.decode().splitlines():
        if line.strip():
            h, p = line.split(None, 1)
            sums[p.strip()] = h
    return hashlib.sha256(data).hexdigest(), sums


def db_record_names() -> list[str]:
    with fsspec.open(DB_URL + "RECORDS", "rb") as f:
        return [p.split("/")[-1] for p in f.read().decode().split()]


def db_record_features(args) -> dict:
    """Read one TPEHG DB record, check its files, and compute the 11 features per signal on the
    entire signal (SE under the digital-units reading of O1, MF and PA from the spectrum)."""
    name, sums = args
    ok = True
    for ext in ("hea", "dat"):
        with fsspec.open(DB_URL + f"tpehgdb/{name}.{ext}", "rb", block_size=2**20) as f:
            ok &= hashlib.sha256(f.read()).hexdigest() == sums[f"tpehgdb/{name}.{ext}"]
    rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
    info = _comments(rec)
    sig = pd.DataFrame(rec.p_signal, columns=rec.sig_name)
    row = {"record": name, "sha256_ok": bool(ok), "samples": rec.sig_len, "fs": rec.fs,
           "gestation": pd.to_numeric(info.get("Gestation"), errors="coerce"),
           "rectime": pd.to_numeric(info.get("Rectime"), errors="coerce")}
    for s, ch in DB_SIGNALS.items():
        x = sig[ch].to_numpy()
        gain = rec.adc_gain[rec.sig_name.index(ch)]
        row[f"{s} gain"] = gain
        f, P = spectrum(bandpass(x, FULL_BAND))
        for b, edges in BANDS.items():
            bm = band_measures(f, P, edges)
            row[f"{s} MF_{b}"], row[f"{s} PA_{b}"] = bm["MF"], bm["PA"]
            row[f"{s} SE_{b}"] = sample_entropy(bandpass(x, edges) * gain, r_mode="abs")
    return row


def adasyn(X: np.ndarray, y: np.ndarray, seed: int, k: int = 5):
    from imblearn.over_sampling import ADASYN
    return ADASYN(n_neighbors=k, random_state=seed).fit_resample(X, y)


def cv_qda_inner(X: np.ndarray, y: np.ndarray, rng: np.random.Generator, balance, k: int = 10,
                 reps: int = 30, positive=1) -> dict:
    """As `cv_qda`, with the balancing applied to each training fold only (`balance(X, y, seed)`);
    the test folds hold only real records."""
    from sklearn.metrics import roc_auc_score
    out = {"Se": [], "Sp": [], "CA": [], "AUC_pooled": []}
    for _ in range(reps):
        fold = stratified_folds(y, k, rng)
        post = np.empty(len(y))
        pred = np.empty(len(y))
        for f in range(k):
            te = fold == f
            Xb, yb = balance(X[~te], y[~te], int(rng.integers(2**31)))
            q = QDA().fit(Xb, yb)
            post[te] = q.log_posterior(X[te])[:, list(q.classes).index(positive)]
            pred[te] = q.predict(X[te])
        out["Se"].append(np.mean(pred[y == positive] == positive))
        out["Sp"].append(np.mean(pred[y != positive] != positive))
        out["CA"].append(np.mean(pred == y))
        out["AUC_pooled"].append(roc_auc_score(y == positive, post))
    return {m: 100 * float(np.mean(v)) for m, v in out.items()}
EOF
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,time; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
h,s=T.db_checksums(); names=T.db_record_names(); print(h,len(names),names[:3])
t=time.time(); r=T.db_record_features((names[0],s)); print(time.time()-t); print(r)
EOF
```

```
6da37c0d996bf7706964f291282861449ccb84005500a1c16aefda3d8fcdbf3e 300 ['tpehg1007', 'tpehg1021', 'tpehg1022']
3.3045334815979004
{'record': 'tpehg1007', 'sha256_ok': True, 'samples': 35180, 'fs': 20, 'gestation': np.int64(35), 'rectime': np.float64(31.3), 'S1 gain': 13107.0, 'S1 MF_B0': 0.313246162592382, 'S1 PA_B0': 1.0, 'S1 SE_B0': 1.6486586255873816, 'S1 MF_B1': 1.3217737350767482, 'S1 PA_B1': 0.011507449491731476, 'S1 SE_B1': 2.7222348360941666, 'S1 MF_B2': 2.6520750426378625, 'S1 PA_B2': 0.0037648497768436122, 'S1 SE_B2': 3.2999436479569826, 'S1 MF_B3': 3.921546333143832, 'S1 PA_B3': 0.0015633718161690562, 'S1 SE_B3': 3.033472601536838, 'S2 gain': 13107.0, 'S2 MF_B0': 0.3007390562819784, 'S2 PA_B0': 1.0, 'S2 SE_B0': 2.2512917986064953, 'S2 MF_B1': 1.3007390562819785, 'S2 PA_B1': 0.00595809105929913, 'S2 SE_B1': 2.503954844758695, 'S2 MF_B2': 2.6293348493462196, 'S2 PA_B2': 0.0004757209662595625, 'S2 SE_B2': 2.6669142841182247, 'S2 MF_B3': 3.95224559408755, 'S2 PA_B3': 0.00020352237283961805, 'S2 SE_B3': 2.977207310709517, 'S3 gain': 13107.0, 'S3 MF_B0': 0.1915861284820921, 'S3 PA_B0': 1.0, 'S3 SE_B0': 1.45667515788169, 'S3 MF_B1': 1.3268902785673677, 'S3 PA_B1': 0.0064619363211908445, 'S3 SE_B1': 1.9811507337373733, 'S3 MF_B2': 2.6532120523024445, 'S3 PA_B2': 0.005127024338326365, 'S3 SE_B2': 2.645918419995204, 'S3 MF_B3': 3.930073905628198, 'S3 PA_B3': 0.0040438735970886675, 'S3 SE_B3': 3.895215887111765}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > db1.py <<'EOF'
import sys,time,pickle,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, pandas as pd
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    h,s=T.db_checksums(); names=T.db_record_names()
    t=time.time()
    with ProcessPoolExecutor(3) as p: rows=list(p.map(T.db_record_features,[(n,s) for n in names]))
    print(time.time()-t)
    db=pd.DataFrame(rows); pickle.dump(db,open('db.pkl','wb'))
    print(db.sha256_ok.all(), db.isna().sum().sum())
EOF
python db1.py; date -u
```

```
352.22588205337524
True 28
Thu Dec  3 03:00:22 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import pickle, pandas as pd, numpy as np
db=pickle.load(open('db.pkl','rb'))
na=db.isna().sum(); print(na[na>0]); print(db[db.isna().any(axis=1)][['record','gestation','rectime']])
db['preterm']=db.gestation<37; db['early']=db.rectime<26
print(pd.crosstab(db.early,db.preterm)); print(db.rectime.describe(), db.samples.describe())
print(db.groupby(['early']).rectime.agg(['min','max','mean']))
EOF
```

```
S1 SE_B0     1
S1 SE_B2     2
S1 SE_B3    14
S2 SE_B1     3
S2 SE_B2     3
S2 SE_B3     2
S3 SE_B3     3
dtype: int64
        record  gestation  rectime
11   tpehg1093       39.4     22.3
15   tpehg1118       39.6     22.6
17   tpehg1120       39.0     22.9
27   tpehg1142       37.0     23.0
54   tpehg1246       40.3     23.1
72   tpehg1301       39.3     24.3
81   tpehg1344       41.0     31.1
86   tpehg1367       39.1     30.6
89   tpehg1372       39.3     22.7
92   tpehg1389       39.6     31.7
100  tpehg1437       38.9     31.0
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > db2.py <<'EOF'
import sys,time,pickle,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/jager-2018')
import tpehgt as T, pandas as pd, numpy as np
db=pickle.load(open('db.pkl','rb'))
K=db.samples-3
for c in db.columns:
    if ' SE_' in c: db[c]=db[c].fillna(np.log(K*(K-1)/2))
db['preterm']=(db.gestation<37).astype(int); db['early']=db.rectime<26
def X_of(sub,sigs):
    names=[f'{s} {f}' for s in sigs for f in T.FEATURES]; return sub[names].to_numpy(), sub.preterm.to_numpy(), names
for tname,sub,sigs in [('early',db[db.early],['S2','S3']),('all',db,['S1','S2','S3'])]:
    X,y,names=X_of(sub,sigs); Xb,yb=T.adasyn(X,y,1)
    print(tname,np.bincount(y),np.bincount(yb))
    cb=pd.Series([T.bhattacharyya(Xb[yb==0,j],Xb[yb==1,j]) for j in range(X.shape[1])],index=names).sort_values(ascending=False)
    print(cb.head(8).round(3).to_dict())
    t=time.time(); r=T.sfs_aggregate(Xb,yb,names,np.random.default_rng(1),runs=10); print('10 runs',time.time()-t,r['n'],r['selected'][:8])
    for k in (5,10):
        rr=T.cv_qda(Xb,yb,np.random.default_rng(2),k=k); print(k,{a:round(b,2) for a,b in rr.items()})
EOF
python db2.py
```

```
early [143  19] [143 140]
{'S3 SE_B3': 0.606, 'S2 SE_B1': 0.517, 'S2 SE_B3': 0.463, 'S2 SE_B2': 0.446, 'S3 PA_B3': 0.439, 'S3 PA_B1': 0.265, 'S3 PA_B2': 0.187, 'S3 SE_B2': 0.102}
10 runs 0.5998318195343018 22 ['S3 SE_B3', 'S2 SE_B1', 'S2 SE_B3', 'S2 SE_B2', 'S3 PA_B3', 'S3 PA_B1', 'S3 PA_B2', 'S3 SE_B2']
5 {'Se': 99.12, 'Sp': 100.0, 'CA': 99.56, 'AUC_pooled': 100.0, 'AUC_fold': 100.0, 'CA_sd': 0.7}
10 {'Se': 99.81, 'Sp': 100.0, 'CA': 99.91, 'AUC_pooled': 100.0, 'AUC_fold': 100.0, 'CA_sd': 0.29}
all [262  38] [262 267]
{'S1 SE_B3': 0.779, 'S1 SE_B0': 0.677, 'S3 SE_B3': 0.6, 'S2 SE_B1': 0.511, 'S1 PA_B2': 0.493, 'S2 SE_B2': 0.422, 'S2 SE_B3': 0.323, 'S1 SE_B2': 0.29}
10 runs 3.0872180461883545 32 ['S1 SE_B0', 'S3 SE_B3', 'S2 SE_B1', 'S1 PA_B2', 'S2 SE_B2', 'S1 SE_B2', 'S1 PA_B1', 'S3 PA_B1']
5 {'Se': 94.71, 'Sp': 96.02, 'CA': 95.36, 'AUC_pooled': 99.21, 'AUC_fold': 99.23, 'CA_sd': 0.73}
10 {'Se': 95.04, 'Sp': 95.64, 'CA': 95.34, 'AUC_pooled': 99.28, 'AUC_fold': 99.31, 'CA_sd': 0.39}
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb2.py",
 "content": "import json, sys\nimport nbformat\nfrom nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook\n\nRESULTS = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}\ncells = []\n\n\ndef md(s):\n    cells.append(new_markdown_cell(s.strip(\"\\n\")))\n\n\ndef code(s, tags=None):\n    c = new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef result(cid):\n    md(RESULTS.get(cid, \"**Result: pending.**\"))\n\n\nmd(open(\"/tmp/claude/header2.md\").read())\n\ncode('''\nimport time\nimport warnings\nimport zlib\nfrom concurrent.futures import ProcessPoolExecutor\n\nimport numpy as np\nimport pandas as pd\n\nimport tpehgt as T\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\n\nPAPER = \"jager-2018\"\nOFFSETS = [0, 1000, 2000, 3000, 4000]\n\n\ndef seed_of(claim, offset=0):\n    \"\"\"The claim's seed (docs/protocol.md, Write the entry); offsets 1000 to 4000 for the spread.\"\"\"\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode()) + offset\n\n\nstarted = time.time()\nsums_sha, sums = T.db_checksums()\nnames = T.db_record_names()\nwith ProcessPoolExecutor(max_workers=3) as pool:\n    db = pd.DataFrame(list(pool.map(T.db_record_features, [(n, sums) for n in names])))\nprint(f\"{len(db)} records of PhysioNet {T.DB_SLUG} {T.DB_VERSION} read and reduced to features in \"\n      f\"{time.time() - started:.0f} s; SHA256SUMS.txt sha256 {sums_sha}\")\n''')\n\nmd('''\n## Data check\n''')\ncode('''\nprint(\"records whose .hea and .dat match SHA256SUMS.txt:\", int(db.sha256_ok.sum()), \"of\", len(db))\nprint(\"sampling rates:\", db.fs.unique().tolist(), \"Hz; gains:\", sorted(set(db[[\"S1 gain\", \"S2 gain\", \"S3 gain\"]].values.ravel())))\nprint(\"record length (min):\", (db.samples / 20 / 60).describe().round(2).to_dict())\ndb[\"preterm\"] = (db.gestation < 37).astype(int)\ndb[\"early\"] = db.rectime < 26\nprint(\"\\\\nrecords by recording time and outcome (preterm: delivery before the 37th week; early: recorded before the 26th week):\")\nprint(pd.crosstab(db.early.map({True: \"early\", False: \"later\"}), db.preterm.map({1: \"preterm\", 0: \"term\"})).to_string())\nprint(\"\\\\nweek of recording, early and later:\", db.groupby(\"early\").rectime.agg([\"min\", \"max\", \"mean\"]).round(1).to_dict(\"index\"))\nse_cols = [c for c in db.columns if \" SE_\" in c]\nundefined = db[se_cols].isna().sum()\nprint(\"\\\\nundefined sample entropies (no match of length m + 1):\", undefined[undefined > 0].to_dict(),\n      \"in\", int(db[se_cols].isna().any(axis=1).sum()), \"records, of which preterm:\",\n      int(db[db[se_cols].isna().any(axis=1)].preterm.sum()))\nK = db.samples - T.SE_M\nfor c in se_cols:\n    db[c] = db[c].fillna(np.log(K * (K - 1) / 2))\nprint(\"\\\\nfeature ranges:\")\nprint(db[[c for c in db.columns if c[:2] in (\"S1\", \"S2\", \"S3\") and \"gain\" not in c]].describe().T[[\"min\", \"50%\", \"max\"]].round(4).to_string())\n''', [\"sanity\"])\nmd('''\nThe paper gives 162 early records (19 preterm, 143 term) and 138 later records (19 preterm, 119\nterm). The recording week splits the records at the 26th week into groups of those sizes, with\nearly records recorded from week 21.6 to 25.4 and later ones from week 27 to 35.6, which is\nconsistent with \"around the 23rd week\" and \"around the 31st week\". All records are stored with\none gain (13107 per mV), so the digital-units reading of the sample entropy tolerance is the same\ntolerance in mV for every record here. Undefined sample entropies are set to their largest finite\nvalue, ln(K (K - 1) / 2), a standard choice; the counts are printed above.\n''')\n\ncode('''\ndef task(name):\n    sub, sigs = (db[db.early], [\"S2\", \"S3\"]) if name == \"early\" else (db, [\"S1\", \"S2\", \"S3\"])\n    cols = [f\"{s} {f}\" for s in sigs for f in T.FEATURES]\n    return sub[cols].to_numpy(), sub.preterm.to_numpy(), cols\n''')\n\nmd('''\n## tpehgdb-pa-top-ranked\n\n> For separating whole preterm and term records of the TPEHG DB, the most significant individual\n> features are again the PA features of B1, B2 and B3.\n''')\ncode('''\nrows = []\nfor off in OFFSETS:\n    for name in (\"early\", \"all\"):\n        X, y, cols = task(name)\n        Xb, yb = T.adasyn(X, y, seed_of(\"tpehgdb-pa-top-ranked\", off))\n        cb = pd.Series([T.bhattacharyya(Xb[yb == 0, j], Xb[yb == 1, j]) for j in range(X.shape[1])],\n                       index=cols).sort_values(ascending=False)\n        top6 = list(cb.index[:6])\n        rows.append({\"offset\": off, \"records\": name, \"n preterm/term\": f\"{(yb == 1).sum()}/{(yb == 0).sum()}\",\n                     \"top 6\": top6, \"first is PA\": \"PA\" in top6[0], \"PA in top 6\": sum(\"PA\" in t for t in top6),\n                     \"S1 PA_B2 (exp 0.222, all)\": cb[\"S1 PA_B2\"], \"S3 PA_B2 (exp 0.083, early)\": cb[\"S3 PA_B2\"],\n                     \"rank of first PA\": int(np.flatnonzero([\"PA\" in c for c in cb.index])[0]) + 1})\n        if off == 0:\n            print(name, \", \".join(f\"{k} {v:.3f}\" for k, v in cb.head(8).items()))\nrk = pd.DataFrame(rows)\nprint()\nprint(rk.drop(columns=\"top 6\").round(3).to_string(index=False))\n''', [\"claim:tpehgdb-pa-top-ranked\"])\nresult(\"tpehgdb-pa-top-ranked\")\n\nmd('''\n## tpehgdb-se-most-selected\n\n> In selecting features to classify TPEHG DB records, sample entropies are the most frequently\n> selected and the highest ranked features, followed by median frequency and then PA.\n''')\ncode('''\nt0 = time.time()\njobs, meta = [], []\nfor off in OFFSETS:\n    for name in (\"early\", \"all\"):\n        X, y, cols = task(name)\n        Xb, yb = T.adasyn(X, y, seed_of(\"tpehgdb-se-most-selected\", off))\n        jobs.append((Xb, yb, cols, seed_of(\"tpehgdb-se-most-selected\", off) + 1))\n        meta.append((off, name))\nwith ProcessPoolExecutor(max_workers=3) as pool:\n    SEL = dict(zip(meta, pool.map(T.selection_job, jobs)))\nprint(f\"selection: {len(SEL)} tasks of 200 SFS runs in {time.time() - t0:.0f} s\")\nrows = []\nfor (off, name), r in SEL.items():\n    top8 = r[\"selected\"][:8]\n    kinds = pd.Series([f.split()[1][:2] for f in r[\"selected\"]]).value_counts().to_dict()\n    rows.append({\"offset\": off, \"records\": name, \"selected\": r[\"n\"], \"first\": top8[0],\n                 \"SE in top 8\": sum(\"SE\" in f for f in top8), \"kinds selected\": kinds,\n                 \"min mean CV MCE\": round(float(r[\"mean_curve\"].min()), 4)})\n    if off == 0:\n        print(name, r[\"n\"], r[\"selected\"])\nsel = pd.DataFrame(rows)\nsel[\"holds\"] = sel[\"first\"].str.contains(\"SE\") & (sel[\"SE in top 8\"] >= 4)\nprint()\nprint(sel.to_string(index=False))\nprint(\"\\\\nboth tasks hold, per seed offset:\", sel.groupby(\"offset\").holds.all().to_dict())\n''', [\"claim:tpehgdb-se-most-selected\"])\nresult(\"tpehgdb-se-most-selected\")\n\nmd('''\n## tpehgdb-table10-classification\n\n> On the TPEHG DB the method classifies preterm and term early records with CA and AUC of 100%\n> (5- and 10-fold), and all records with CA 95.75% and AUC 99.17% (5-fold) and CA 96.33% and AUC\n> 99.44% (10-fold).\n''')\ncode('''\nPAPER_SUBSET = {\"early\": None, \"all\": [c for c in task(\"all\")[2] if c != \"S3 PA_B2\"]}\nexp10 = {(\"early\", 5): (100, 100), (\"early\", 10): (100, 100), (\"all\", 5): (95.75, 99.17), (\"all\", 10): (96.33, 99.44)}\ntol = {\"early\": (1, 1), \"all\": (None, None)}\nrows = []\nfor off in OFFSETS:\n    rng = np.random.default_rng(seed_of(\"tpehgdb-table10-classification\", off))\n    for name in (\"early\", \"all\"):\n        X, y, cols = task(name)\n        Xb, yb = T.adasyn(X, y, seed_of(\"tpehgdb-se-most-selected\", off))\n        for reading, subset in [(\"(a) paper's features\", PAPER_SUBSET[name] or cols),\n                                (\"(b) selection rerun\", SEL[(off, name)][\"selected\"])]:\n            idx = [cols.index(c) for c in subset]\n            for k in (5, 10):\n                r = T.cv_qda(Xb[:, idx], yb, rng, k=k)\n                ca, auc = exp10[(name, k)]\n                tca = 1 if name == \"early\" else 0.1 * ca\n                tauc = 1 if name == \"early\" else 0.1 * auc\n                rows.append({\"offset\": off, \"records\": name, \"features\": reading, \"n\": len(idx), \"folds\": k,\n                             \"Se\": r[\"Se\"], \"Sp\": r[\"Sp\"], \"CA\": r[\"CA\"], \"AUC\": r[\"AUC_pooled\"],\n                             \"AUC per fold\": r[\"AUC_fold\"], \"exp CA\": ca, \"exp AUC\": auc,\n                             \"within\": abs(r[\"CA\"] - ca) <= tca and abs(r[\"AUC_pooled\"] - auc) <= tauc})\nt10 = pd.DataFrame(rows)\nprint(t10[t10.offset == 0].drop(columns=\"offset\").round(2).to_string(index=False))\nprint(\"\\\\nvalues within tolerance (of 4 settings x 2 values), per reading and seed offset:\")\nprint(t10.groupby([\"features\", \"offset\"]).within.sum().unstack().to_string())\nprint(\"\\\\nrange over the five seeds:\")\nprint(t10.groupby([\"records\", \"features\", \"folds\"])[[\"CA\", \"AUC\"]].agg([\"min\", \"max\"]).round(2).to_string())\n''', [\"claim:tpehgdb-table10-classification\"])\ncode('''\n# Variant: ADASYN on the training folds only, so that no synthetic record is tested and no\n# synthetic record built from a test record is trained on.\nrows = []\nrng = np.random.default_rng(seed_of(\"tpehgdb-table10-classification\", 1))\nfor name in (\"early\", \"all\"):\n    X, y, cols = task(name)\n    idx = [cols.index(c) for c in (PAPER_SUBSET[name] or cols)]\n    for k in (5, 10):\n        r = T.cv_qda_inner(X[:, idx], y, rng, T.adasyn, k=k)\n        rows.append({\"records\": name, \"folds\": k, \"n preterm/term\": f\"{y.sum()}/{(y == 0).sum()}\", **r})\nprint(\"ADASYN inside the training folds, paper's features, claim seed + 1:\")\nprint(pd.DataFrame(rows).round(2).to_string(index=False))\n''', [\"claim:tpehgdb-table10-classification\"])\nresult(\"tpehgdb-table10-classification\")\n\nmd('''\n## tpehgdb-outperforms\n\n> On all TPEHG DB records the proposed method gives a classification performance comparable to\n> and slightly higher than other published methods, and 100% accuracy on early records.\n''')\ncode('''\nz = t10[(t10.offset == 0) & (t10.features == \"(a) paper's features\")].set_index([\"records\", \"folds\"])\nprint(f\"all records, 10-fold: CA {z.loc[('all', 10), 'CA']:.2f} (> 96.25?), AUC {z.loc[('all', 10), 'AUC']:.2f} (> 99?)\")\nprint(f\"early records: CA {z.loc[('early', 10), 'CA']:.2f} (10-fold), {z.loc[('early', 5), 'CA']:.2f} (5-fold) (> 97?)\")\nout = []\nfor (off, reading), g in t10.groupby([\"offset\", \"features\"]):\n    z = g.set_index([\"records\", \"folds\"])\n    out.append({\"offset\": off, \"features\": reading,\n                \"holds\": bool(z.loc[(\"all\", 10), \"CA\"] > 96.25 and z.loc[(\"all\", 10), \"AUC\"] > 99\n                              and z.loc[(\"early\", 10), \"CA\"] > 97)})\nprint(pd.DataFrame(out).to_string(index=False))\n''', [\"claim:tpehgdb-outperforms\"])\nresult(\"tpehgdb-outperforms\")\n\nmd(open(\"/tmp/claude/summary2.md\").read())\ncode('''\nprint(f\"notebook ran in {(time.time() - started) / 60:.1f} min\")\n''')\n\nnb = new_notebook(cells=cells)\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbformat.write(nb, \"entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb\")\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb2.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
a=s.index('section("tpehgdb-pa-top-ranked, tpehgdb-se-most-selected')
b=s.index('md(open("/tmp/claude/tpehgdb.md").read())')
cell=s[a:b]
s=s[:a]+s[b:]
open('build_nb.py','w').write(s)
# extract the code body for nb2
body=cell[cell.index("code('''")+8: cell.index("''', [\"claim:tpehgdb-pa-top-ranked\"")]
body=body.replace('import fsspec\nimport hashlib\nimport wfdb\n','import fsspec\nimport hashlib\nimport wfdb\n')
s2=open('build_nb2.py').read()
anchor="code('''\ndef task(name):"
ins = "md('''\nThe sample entropies here use the digital-units reading of the tolerance (O1). The cell below times the other\nreading, r = 0.15 times the standard deviation (O1 a), on one record, to show why it is not run on the 300\nrecords.\n''')\ncode('''"+body+"''')\n\n"
s2=s2.replace(anchor, ins+anchor)
open('build_nb2.py','w').write(s2)
EOF
grep -n "t_std\|DB_URL = " build_nb2.py | head; grep -c tpehgdb build_nb.py
```

```
102:DB_URL = "https://physionet.org/files/tpehgdb/1.0.1/"
119:t_std = time.time() - t0
124:print(f"one whole signal, SE in B0 to B3: O1 a {t_std:.1f} s, digital-units reading {t_dig:.1f} s")
125:print(f"estimate for {n_signals} signals (300 records x S1, S2, S3), one process: O1 a {n_signals * t_std / 3600:.1f} h, "
126:      f"digital units {n_signals * t_dig / 60:.0f} min; with three processes O1 a {n_signals * t_std / 3600 / 3:.1f} h")
1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
a='''                           feat.rectype.str.lower() + " " + feat.type))
for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV"),
                   ("SEdig_B1", "O1 b, r = 0.15 digital units")]:'''
b='''                           feat.rectype.str.lower() + " " + feat.type))
F["SEdig_filled_B1"] = feat_dig["SE_B1"]
print("undefined SE in B1 under the digital-units reading, set to the largest finite value:",
      F[F.SEdig_B1.isna()].groupby(["g", "signal"]).size().to_dict(), "\\\\n")
for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV"),
                   ("SEdig_filled_B1", "O1 b, r = 0.15 digital units"),
                   ("SEdig_B1", "O1 b, r = 0.15 digital units, undefined values left out")]:'''
assert a in s; s=s.replace(a,b); open('build_nb.py','w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

Now running the TPEHG DB notebook in full (estimated about 12 min).

**Agent calls Bash**

```bash
cd /tmp/claude && for f in header2 summary2; do echo "# $f" > $f.md; done; . $TMPDIR/dev/bin/activate && python build_nb2.py && cd entries/jager-2018 && sed "s/reproduce_jager_2018.ipynb/reproduce_jager_2018_tpehgdb.ipynb/" $TMPDIR/runnb.py > $TMPDIR/runnb2.py && python $TMPDIR/runnb2.py $TMPDIR/out2.ipynb 2>&1 | grep -v WARN | tail -3; date -u
```

```
23 cells

[31mKeyError[39m: 'S1 PA_B2'

Thu Dec  3 03:08:08 UTC 2026
```

**Agent calls Bash**

```bash
cd /tmp/claude && sed -i 's/cb\["S1 PA_B2"\]/cb.get("S1 PA_B2", np.nan)/' build_nb2.py && . $TMPDIR/dev/bin/activate && python build_nb2.py && cd entries/jager-2018 && python $TMPDIR/runnb2.py $TMPDIR/out2.ipynb 2>&1 | grep -v WARN | tail -3; date -u
```

```
23 cells
ran in 589.3542373180389
Thu Dec  3 03:18:01 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/out2.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print('##### cell',i,c.metadata.get('tags',[]))
    for o in c.get('outputs',[]):
        if o.output_type=='error': print('ERR', o.ename, o.evalue)
        if o.output_type=='stream': print(o.text[:6000])
EOF
```

```
##### cell 1 []
300 records of PhysioNet tpehgdb 1.0.1 read and reduced to features in 358 s; SHA256SUMS.txt sha256 6da37c0d996bf7706964f291282861449ccb84005500a1c16aefda3d8fcdbf3e

##### cell 3 ['sanity']
records whose .hea and .dat match SHA256SUMS.txt: 300 of 300
sampling rates: [20.0, 20.00011] Hz; gains: [np.float64(13107.0)]
record length (min): {'count': 300.0, 'mean': 29.6, 'std': 1.08, 'min': 12.55, '25%': 29.38, '50%': 29.46, '75%': 30.0, 'max': 33.23}

records by recording time and outcome (preterm: delivery before the 37th week; early: recorded before the 26th week):
preterm  preterm  term
early                 
early         19   143
later         19   119

week of recording, early and later: {False: {'min': 27.0, 'max': 35.6, 'mean': 31.1}, True: {'min': 21.6, 'max': 25.4, 'mean': 23.1}}

undefined sample entropies (no match of length m + 1): {'S1 SE_B0': 1, 'S1 SE_B2': 2, 'S1 SE_B3': 14, 'S2 SE_B1': 3, 'S2 SE_B2': 3, 'S2 SE_B3': 2, 'S3 SE_B3': 3} in 21 records, of which preterm: 0

feature ranges:
             min     50%      max
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb2.py').read()
a='''print("ADASYN inside the training folds, paper's features, claim seed + 1:")
print(pd.DataFrame(rows).round(2).to_string(index=False))'''
b=a+'''
for name in ("early", "all"):
    X, y, cols = task(name)
    Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-se-most-selected"))
    print(f"{name}: {X.shape[1]} features; rank of the preterm covariance with ADASYN on all records "
          f"{np.linalg.matrix_rank(np.cov(Xb[yb == 1], rowvar=False))} ({(y == 1).sum()} real preterm records, "
          f"{(yb == 1).sum()} after ADASYN); term {np.linalg.matrix_rank(np.cov(Xb[yb == 0], rowvar=False))}")'''
assert a in s; s=s.replace(a,b); open('build_nb2.py','w').write(s)
EOF
cat schemas/attempt.schema.json | python -c "import json,sys; d=json.load(sys.stdin); print(json.dumps(d,indent=0)[:9000])"
```

```
Exit code 1
cat: schemas/attempt.schema.json: No such file or directory
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import json,sys; d=json.load(sys.stdin); print(json.dumps(d,indent=0)[:9000])
                       ~~~~~~~~~^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 298, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

**Agent calls Bash**

```bash
python -c "
import json; d=json.load(open('schemas/attempt.schema.json'))
def show(p,ind=0,depth=0):
    if depth>4: return
    for k,v in p.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum','') , ('REQ' if k in p.get('required',[]) else ''))
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
show(d)
"; grep -l "with_inputs\|data: elsewhere" attempts/*.yaml | head -3
```

```
schema_version   REQ
id string  REQ
datasets array  REQ
  archive string  REQ
  id string  REQ
  version string  REQ
  modified string  
  doi string  
  relation  ['primary', 'reuses'] REQ
missing_datasets array  
  archive string  
  id string  
  name string  
  why string  REQ
paper string  REQ
date string  REQ
entry string  
deprecated object  
  date string  REQ
  reason string  REQ
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A6 "^inputs" attempts/andrews-2024-01.yaml | head -30; grep -rn "elsewhere" docs/protocol.md docs/design.md | head; date -u
```

```
279-  statement: The conversion to volts is 6.29 uV per count for slices 1A to 8D and 1.57 uV per count
280-    for 9E to 12G, a gain difference that the dandiset does not describe.
281:inputs:
282-- what: The paper's network simulation (Simulation/environment.yml, Simulation/simulation.py and
283-    Simulation/models/izh_cond_exp2syn.nestml), built and run by the simulation-dampening section.
284-  source: https://github.com/braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b
285-verifications:
286-- date: '2026-11-10'
287-  kind: agent
docs/protocol.md:149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
docs/protocol.md:156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
docs/protocol.md:161:     recordings of its own, or on other data, are `data: elsewhere` when they
docs/protocol.md:237:4. Decide what comes from outside the dataset. Data from elsewhere may be
docs/protocol.md:246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
docs/protocol.md:247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
docs/protocol.md:279:   - `elsewhere` is for a claim whose data the dataset does not hold at
docs/protocol.md:299:     `data: elsewhere` instead (step 4).
docs/design.md:118:  elsewhere. This is the guard against a result that only looks right.
Thu Dec  3 03:18:33 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,pickle,numpy as np,pandas as pd; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    g=r['gain'][0]
    for s in T.SIGNALS:
        y=T.bandpass(r['signal'][T.RAW_CHANNEL[s]].to_numpy(),T.BANDS['B1'])
        for _,iv in r['intervals'].iterrows():
            seg=y[iv.start:iv.end]; K=len(seg)-3
            v=T.sample_entropy(seg*g,r_mode='abs')
            rows.append({'g':('non-pregnant dummy' if r['rectype']=='Non-pregnant' else r['rectype'].lower()+' '+iv.type),'signal':s,'se':v if not np.isnan(v) else np.log(K*(K-1)/2),'nan':np.isnan(v)})
d=pd.DataFrame(rows)
print(d.groupby(['g','signal']).se.median().unstack().round(3)); print(d.groupby(['g','signal'])['nan'].sum().unstack())
EOF
```

```
signal                   S1     S2     S3   TOCO
g                                               
non-pregnant dummy   13.863  2.197  3.135  1.230
preterm contraction   0.687  0.634  0.637  0.311
preterm dummy         0.593  0.512  0.542  0.286
term contraction      0.774  0.795  0.718  0.314
term dummy            0.606  0.606  0.582  0.299
signal               S1  S2  S3  TOCO
g                                    
non-pregnant dummy   39  20  26     0
preterm contraction   0   0   0     0
preterm dummy         0   0   0     0
term contraction      0   0   0     0
term dummy            0   0   0     0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p /tmp/claude && cat > /tmp/claude/results1.py <<'PYEOF'
import json
R = {}
R["tpehgt-composition"] = """**Result: partially reproduced.** 15 of the 16 values hold. The record counts (13, 13, 5) and interval counts (47, 47, 53, 53, 53) are exact, the mean recording week is 30.19 (SD 2.76) and the mean delivery weeks 33.69 (SD 1.97) and 38.08 (SD 1.04), as printed. The mean lengths of preterm and term contraction and dummy intervals are 81.9, 88.1, 83.0 and 88.5 s, within 10% of 82, 88, 83 and 89 s. The mean length of the 53 non-pregnant dummy intervals is 102.2 s (SD 36.7), outside 92 +- 9.2 s; their SD matches the printed 37 s."""
R["labor-split-counts"] = """**Result: reproduced.** With labor taken as delivery at most three weeks after recording, the intervals of each type split into 35 preterm nonlabor, 12 preterm labor, 41 term nonlabor and 12 term labor, the paper's counts. With delivery less than three weeks after recording, the term groups are 46 and 7 (tpehgt_t002, recorded in week 34 with delivery in week 37, moves to nonlabor)."""
R["fig5-6-example-spectrograms"] = """**Result: reproduced.** The time-averaged fraction of 0.08 to 5 Hz power that lies in B1 is higher for tpehgt_t011 than for tpehgt_p006 in S3 (0.113 against 0.038, ratio 2.99) and in TOCO (0.146 against 0.043, ratio 3.38) with the order 4 filter, and the ratios are 3.13 and 3.43 with order 2. PA in B1 of the entire signal is also higher for the term record, in S3 (0.102 against 0.032) and in TOCO (0.276 against 0.007)."""
R["fig7-b1-peak-frequency"] = """**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65 Hz: 24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz, and 2 above 1.65 Hz. The upper end of reading (a), 1.439 Hz, is within 1.5 +- 0.15 Hz; the lower ends, 1.014 and 1.000 Hz, are not within 1.2 +- 0.12 Hz."""
R["harmonics-b2-b3"] = """**Result: reproduced.** In the 84 term nonlabor intervals of S2 and S3 with PA in B1 at or above their group's median, the B2 peak lies within 0.1 Hz of twice the B1 peak and the B3 peak within 0.1 Hz of three times it in 44 intervals (0.524), above half. The fraction is 0.333 to 0.714 by signal and interval type, and 0.292 (21 of 72) under the same rule in preterm nonlabor intervals."""
R["table1-contraction-pa-b1"] = """**Result: not reproduced.** 4 of the 16 medians lie within 10% of Table 1 with the main reading, 5 with a filter of order 2, 3 with zero padding and 4 with the depositors' filtered channel; the group order within each signal differs from the printed one in every reading. The largest departures are S3 term labor (0.032 against 0.065) and S2 term labor (0.022 against 0.039). The TOCO pattern holds: term nonlabor is highest (0.103 against 0.123 printed) and term labor lowest (0.013, as printed)."""
R["table1-dummy-pa-b1"] = """**Result: not reproduced.** 5 of the 16 medians lie within 10% of Table 1 with the main reading, 8 with a filter of order 2, 7 with zero padding and 5 with the depositors' filtered channel; the group order within each signal differs from the printed one in every reading. S1 term labor is 0.581 against 0.328 and S3 term nonlabor 0.208 against 0.132; TOCO term nonlabor (0.086 against 0.084) and S2 term labor (0.050 against 0.055) are within 10%."""
R["table1-ratio-toco-s2"] = """**Result: not reproduced.** With the main reading the TOCO ratio is the largest of the four signals in all four comparisons (4.77 and 6.96 term nonlabor to preterm nonlabor, 3.77 and 4.20 to the larger preterm median), but S2 is second only for the dummy maximum ratio; S3 is second in the other three (2.85 against S2 1.85, contraction). One of the eight printed values is within 10% (S2, dummy, maximum ratio, 3.50 against 3.31). With a filter of order 2 the order holds in three of four."""
R["fig13-dummy-above-contraction"] = """**Result: partially reproduced.** The dummy median of PA in B1 is above the contraction median in 11 of the 12 group and EHG signal pairs; the exception is S2 preterm labor (ratio 0.88). The TOCO dummy to contraction ratios are 0.58 (preterm nonlabor, just below 0.58 before rounding), 0.76, 0.84 and 1.25 with the main reading, and within 0.58 to 1.61 in the three variants. With 11 pairs the criterion gives partially reproduced."""
R["fig13-s1-strongest-dummy"] = """**Result: reproduced.** For dummy intervals the median PA in B1 is highest in S1 in all four groups (0.132, 0.182, 0.289 and 0.581, against at most 0.214 in the other signals), and in every reading."""
R["term-above-preterm-pa-b1"] = """**Result: partially reproduced.** On the SMOTE-balanced sets the term mean of PA in B1 is above the preterm mean in all six cases. Under the claim's seed p is below 0.01 in four: TOCO contraction (p = 0.0001) and S2, S3 and TOCO dummy (p at most 2.1e-06 to 2.3e-05), while S2 and S3 contraction give p = 0.0114 and 0.0107. Over the five seeds those two range from 0.0076 to 0.0114 and from 0.0080 to 0.0107, and all six hold under the other four seeds, so the outcome is seed sensitive. On the unbalanced 47 against 53 intervals, S2 and S3 contraction give p = 0.015 and 0.016."""
R["fig13-term-labor-drop"] = """**Result: reproduced.** The TOCO median of term labor is below half the term nonlabor median for contraction (ratio 0.13) and dummy intervals (0.19), and the term nonlabor TOCO median is above both preterm medians for both types, in every reading. In S2 and S3 the term labor medians are 0.77 and 0.66 of term nonlabor for contraction and 0.59 and 1.03 for dummy intervals, so the drop holds in S2 and not in S3 dummy intervals, as in Table 1. From preterm nonlabor to preterm labor the medians change by factors of 0.97 to 2.44."""
R["fig15-nonpregnant-like-preterm"] = """**Result: partially reproduced.** Under each reading the non-pregnant median of PA in B1 is closer to the preterm than to the term median in S1, S2 and S3, and closer to the term median in TOCO: 0.061 against preterm 0.022 and term 0.081 for contraction, 0.016 and 0.044 for dummy intervals, 0.018 and 0.064 pooled. Three of four signals give partially reproduced."""
R["fig15-dummy-more-separable"] = """**Result: partially reproduced.** The Bhattacharyya criterion of PA in B1 is higher for dummy than for contraction intervals in S2 (0.822 against 0.525), S3 (0.537 against 0.442) and TOCO (1.058 against 0.680), and lower in S1 (0.109 against 0.474), under all five seeds. None of the six values printed in Table 2 is within 10%: the measured values are 2.2 to 8.2 times the printed ones."""
R["fig16-se-b1-toco"] = """**Result: not reproduced, under the digital-units reading adopted for the sample entropy (an assumption).** With r = 0.15 digital units, (ii) and (iii) hold: the non-pregnant TOCO median (1.230) is above the pregnant TOCO medians (0.286 to 0.314), and in every pregnant group TOCO is below S1, S2 and S3 (0.512 to 0.795). (i) fails: the non-pregnant EHG medians are higher than TOCO (S1 13.86, S2 2.20, S3 3.14), since the sample entropy is undefined in 39, 20 and 26 of their 53 intervals. With r = 0.15 SD (O1 a), (i) and (ii) hold (non-pregnant TOCO 0.689 against EHG at most 0.498 and pregnant TOCO at most 0.568) and (iii) holds in one of four groups, which the criterion calls partially reproduced. With r = 0.15 mV every value is 0."""
R["table2-pa-top-ranked"] = """**Result: reproduced.** In each of the four rankings (contraction and dummy, S2 with S3 and S2 with TOCO) the three top-ranked features are PA features, under both readings of the sample entropy and all five seeds. S2 PA in B2 ranks first in three of the four (TOCO PA in B1 first with S2 and TOCO, contraction), as against four of four in Table 2."""
R["table3-pa-b1-classification"] = """**Result: not reproduced.** 10 of the 12 CA values are within 10% of Table 3 under every seed; S2 with TOCO contraction intervals gives 65.77% (nonlabor, against 75.61%) and 64.21% (all intervals, against 74.53%). For nonlabor intervals with S2 and TOCO, dummy intervals give CA 78.50%, Se 93.6% and Sp 63.4% (paper 76.83%, 90% and 63%) and AUC 79.43% (82.70%), above contraction (65.77%). Over all intervals, dummy CA (72.30%) is above contraction CA (64.21%), the reverse of the paper, and the contraction AUC is 62.91% against 76.82%."""
R["table4-s2-se-b2-most-selected"] = """**Result: not reproduced, under the digital-units reading (an assumption); seed sensitive.** Under the claim's seed S2 SE in B2 is selected in 7 of the 8 tasks and ranks first or second in 2 (at least 4 needed), and S2 SE in B3 is selected in all 8 and ranks first or second in 5. Under the other four seeds S2 SE in B2 is selected in all 8 and is among the most often selected, ranking first or second in 2 or 3, which the criterion calls partially reproduced. With r = 0.15 SD it is selected in 6 to 8 tasks and never ranks first or second, and S2 MF in B2 or S3 SE in B2 rank first or second 3 or 4 times."""
R["table5ab-preterm-term-classification"] = """**Result: not reproduced, under the digital-units reading (an assumption).** At most 4 of the 8 CA and AUC values are within 10% under any feature reading and seed. With the subsets of Table 4 the CA values are 77.20% and 85.06% (S2 and S3, contraction and dummy) and 77.83% and 84.47% (S2 and TOCO), against 88.68%, 88.79%, 90.57% and 91.51%; with the selection rerun, 87.70%, 90.06%, 86.04% and 88.33%. Dummy CA exceeds contraction CA in both signal pairs with the Table 4 subsets (by 7.86 and 6.64 points) and with the rerun under the claim's seed (2.36 and 2.30). With r = 0.15 SD at most 4 values hold as well."""
R["table5cd-labor-nonlabor-classification"] = """**Result: not reproduced, under the digital-units reading (an assumption).** 4 of the 8 values are within 10% under every feature reading and seed. The CA values are within tolerance or close (87.48%, 92.37%, 84.34% and 86.78% with the Table 4 subsets, 94.63%, 96.40%, 95.53% and 93.77% with the rerun, against 88.82%, 93.42%, 92.11% and 92.11%), but the AUC values are higher than printed, for example 95.11% and 99.28% for S2 and S3 contraction against 87.79%. Dummy CA exceeds contraction CA for S2 and S3 under both feature readings (by 4.89 and 1.78 points). With r = 0.15 SD 4 values hold as well."""
R["table6-nonpregnant-one-toco-feature"] = """**Result: not reproduced.** Under the digital-units reading, the selection with S2 and TOCO keeps a single TOCO sample entropy in three of the four tasks, but in B1, not B2 or B3, and 17 features against term contraction intervals; with S2 and S3 it keeps 2, 2, 3 and 2 features against the printed 6, 3, 5 and 2, two of them within one. With r = 0.15 SD it keeps 9 to 15 features in every task. Sample entropies are selected in all eight tasks under both readings and all seeds. Both readings give the same outcome."""
R["table7-nonpregnant-classification"] = """**Result: reproduced, under the digital-units reading (an assumption).** All eight CA values are at least 98% with the subsets of Table 6 (lowest 98.96%) and with the selection rerun (lowest 99.21%), under all five seeds. Against preterm contraction intervals with S2 and S3, the Table 6 subset gives CA 99.06% and AUC 99.28%, against the printed 99.06% and 99.78%; the single TOCO sample entropies of Table 6 give 100% against preterm intervals. With r = 0.15 SD the Table 6 subsets give CA 43.52% to 92.86% and the rerun 95.94% to 99.94% (three of eight at least 98%), which would not reproduce the claim."""
json.dump(R, open('/tmp/claude/results1.json','w'), indent=1)
PYEOF
python /tmp/claude/results1.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,pickle; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
recs=pickle.load(open('recs.pkl','rb')); feat,v=pickle.load(open('feat.pkl','rb'))
g=T.record_table(recs,'<=3'); F=feat.merge(g,on='record')
m=F[F.signal=='TOCO'].groupby(['group','type']).PA_B1.median().unstack()
print((m.dummy/m.contraction).round(4))
EOF
sed -i 's/f"TOCO dummy\/contraction ratios {toco.round(2).to_dict()}/f"TOCO dummy\/contraction ratios {toco.round(3).to_dict()}/' /tmp/claude/build_nb.py; grep -n "toco.round(3)" /tmp/claude/build_nb.py
```

```
group
non-pregnant           NaN
preterm labor       0.7571
preterm nonlabor    0.5764
term labor          1.2479
term nonlabor       0.8421
dtype: float64
530:          f"TOCO dummy/contraction ratios {toco.round(3).to_dict()}; all within 0.58 to 1.61: "
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
import json
R=json.load(open('results1.json'))
R["fig13-dummy-above-contraction"]="""**Result: partially reproduced.** The dummy median of PA in B1 is above the contraction median in 11 of the 12 group and EHG signal pairs; the exception is S2 preterm labor (ratio 0.88). The TOCO dummy to contraction ratios are 0.576 (preterm nonlabor), 0.757, 0.842 and 1.248 with the main reading, so one lies just below 0.58; in the three variants all four lie within 0.58 to 1.61. With 11 EHG pairs the criterion gives partially reproduced."""
json.dump(R,open('results1.json','w'),indent=1)
EOF
echo done
```

```
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
import json
R=json.load(open('results1.json'))
for k in ("table1-contraction-pa-b1","table1-dummy-pa-b1"):
    R[k]=R[k].replace("the group order within each signal differs from the printed one in every reading","in no reading is the order of the four groups as printed in all four signals")
R["term-above-preterm-pa-b1"]=R["term-above-preterm-pa-b1"].replace("(p at most 2.1e-06 to 2.3e-05)","(p from 2e-06 to 2.3e-05)")
R["fig15-dummy-more-separable"]=R["fig15-dummy-more-separable"].replace("2.2 to 8.2 times","2.5 to 8.2 times")
R["table2-pa-top-ranked"]=R["table2-pa-top-ranked"].replace("ranks first in three of the four (TOCO PA in B1 first with S2 and TOCO, contraction), as against four of four in Table 2.","ranks first in three of the four under the claim's seed (TOCO PA in B1 is first with S2 and TOCO, contraction), as against four of four in Table 2.")
json.dump(R,open('results1.json','w'),indent=1)
EOF
date -u
```

```
Thu Dec  3 03:19:58 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -W ignore - <<'EOF'
import sys,pickle,zlib,numpy as np,pandas as pd; sys.path.insert(0,'entries/jager-2018')
import tpehgt as T
db=pickle.load(open('db.pkl','rb')); K=db.samples-3
for c in db.columns:
    if ' SE_' in c: db[c]=db[c].fillna(np.log(K*(K-1)/2))
db['preterm']=(db.gestation<37).astype(int); db['early']=db.rectime<26
for name in ('early','all'):
    sub,sigs=(db[db.early],['S2','S3']) if name=='early' else (db,['S1','S2','S3'])
    cols=[f'{s} {f}' for s in sigs for f in T.FEATURES]; X=sub[cols].to_numpy(); y=sub.preterm.to_numpy()
    Xb,yb=T.adasyn(X,y,zlib.crc32(b"jager-2018/tpehgdb-se-most-selected"))
    print(name,X.shape[1],np.linalg.matrix_rank(np.cov(Xb[yb==1],rowvar=False)),(y==1).sum(),(yb==1).sum(),np.linalg.matrix_rank(np.cov(Xb[yb==0],rowvar=False)))
EOF
```

```
early 22 18 19 140 22
all 33 33 38 267 33
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && cat > results2.py <<'PYEOF'
import json
R = {}
R["tpehgdb-pa-top-ranked"] = """**Result: not reproduced, under the digital-units reading of the sample entropy (an assumption).** Ranked by the Bhattacharyya criterion on the ADASYN-balanced sets, the top-ranked feature is a sample entropy in both tasks and under all five seeds (S3 SE in B3, 0.579, for early records; S1 SE in B3, 0.781, for all records). The first PA feature ranks 3rd to 5th, and the top six for all records hold one PA feature (S1 PA in B2, 0.530 against the printed 0.222). S3 PA in B2 for early records is 0.170 against 0.083. The reading r = 0.15 SD was not run on these records (estimated 5.3 h)."""
R["tpehgdb-se-most-selected"] = """**Result: not reproduced, under the digital-units reading (an assumption); seed sensitive.** Under the claim's seed the first selected feature is a sample entropy in both tasks (S3 SE in B3), but the eight top-ranked features hold 2 sample entropies for early records and 4 for all records, and the criterion needs at least 4 in both. Both tasks hold only under the seed plus 3000. The selection keeps 22 features for early and 33 (32 under one seed) for all records, against the printed 22 and 32, within tolerance; sample entropies and median frequencies are selected equally often (8 and 8 of 22, 12 and 12 of 33)."""
R["tpehgdb-table10-classification"] = """**Result: reproduced, under the digital-units reading (an assumption).** With ADASYN applied before cross-validation, as the paper reports, the early records give CA 99.96% and 100.00% (5- and 10-fold) and AUC 100%, and all records CA 94.42% and 94.60% and AUC 98.85% and 98.98% with the paper's 32 features; all eight values are within tolerance under both feature readings and all five seeds (CA for all records 94.42% to 95.67%). With ADASYN on the training folds only, QDA assigns every preterm record to term (Se 0%, AUC 48.6% to 50.0%): the early preterm class, 19 real records and their interpolations, has a covariance of rank 18 in 22 features, so the perfect result before cross-validation depends on synthetic records built from the test records."""
R["tpehgdb-outperforms"] = """**Result: not reproduced, under the digital-units reading (an assumption).** For all records with 10 folds, CA is 94.60% and AUC 98.98% under the claim's seed, below Acharya et al.'s 96.25% and Ahmed et al.'s 99%; over the five seeds and both feature readings CA reaches at most 95.67% and AUC 99.33%, never both above. The early records give CA 100.00% (10-fold), above 97%."""
json.dump(R, open('/tmp/claude/results2.json','w'), indent=1)
PYEOF
python results2.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
import json
R=json.load(open('results2.json'))
R["tpehgdb-outperforms"]=R["tpehgdb-outperforms"].replace("over the five seeds and both feature readings CA reaches at most 95.67% and AUC 99.33%, never both above.","over the five seeds and both feature readings CA is at most 95.67%, never above 96.25% (AUC up to 99.33%).")
json.dump(R,open('results2.json','w'),indent=1)
d=json.load(open('targets/physionet.json'))
t=[x for x in (d if isinstance(d,list) else d.get('targets',[])) if x['id']=='tpehgt'][0]
rows=[f"| {f['path']} | {f['sha256']} |" for f in t['files'] if f['path']!='journal.pone.0202125.pdf']
open('hashes.md','w').write("\n".join(rows))
print(len(rows))
EOF
```

```
95
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && cat > header.md <<'EOF'
# Reproducing Jager et al. (2018) on PhysioNet tpehgt

Paper. Jager F, Libenšek S, Geršak K (2018). Characterization and automatic classification of
preterm and term uterine records. PLoS ONE 13(8): e0202125.
[doi:10.1371/journal.pone.0202125](https://doi.org/10.1371/journal.pone.0202125). The claims file
(`claims/jager-2018.yaml`) was written from the version of record (Europe PMC, PMC6112643): main
text, Methods, legends and Tables 1 to 11. The paper links no code.

Dataset. PhysioNet [tpehgt](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG
DataSet with Tocogram, version 1.0.0 (doi:10.13026/c2166r). The claims file names this DOI, and
1.0.0 is the only published version, so it is pinned. Files are streamed from
`https://physionet.org/files/tpehgt/1.0.0/` and checked against that version's SHA256SUMS.txt
(sha256 d5af6dcab7758b1d053c8c26770e31a704db25f54b8f9415257b756b61c57dee, as in the registry's
target list). The copy of the paper deposited with the data (`journal.pone.0202125.pdf`) is not
read.

What it holds. 31 records of 30 min at 20 Hz: 13 preterm and 13 term records of pregnant women
and 5 of non-pregnant women, each with the raw signals S1, S2, S3 and TOCO and the depositors'
0.08 to 5 Hz filtered copy of each, and manual annotations of 100 contraction and 153 dummy
intervals. Everything the TPEHGT claims need is in it.

Outside data. Four claims rest on the Term-Preterm EHG Database (PhysioNet tpehgdb 1.0.1,
doi:10.13026/C2FW2V), which the paper analyses as published data (claims `data: elsewhere`).
They are tested in the second notebook, `reproduce_jager_2018_tpehgdb.ipynb`.

Methods. The labels M1 to M9 (methods taken from the paper) and O1 to O9 (details the paper
leaves open, with the readings it allows) are those of the claims file; `tpehgt.py` says where
each parameter comes from. The sample entropy tolerance (O1) changes outcomes: the claims that
use it are run under r = 0.15 times the standard deviation and under r = 0.15 in the units the
values are stored in, and their outcomes rest on the second as an assumption (see the summary).

| Claim | Tested here |
|---|---|
| tpehgt-composition | yes |
| labor-split-counts | yes |
| fig5-6-example-spectrograms | yes |
| fig7-b1-peak-frequency | yes |
| harmonics-b2-b3 | yes |
| table1-contraction-pa-b1 | yes |
| table1-dummy-pa-b1 | yes |
| table1-ratio-toco-s2 | yes |
| fig13-dummy-above-contraction | yes |
| fig13-s1-strongest-dummy | yes |
| term-above-preterm-pa-b1 | yes |
| fig13-term-labor-drop | yes |
| fig15-nonpregnant-like-preterm | yes |
| fig15-dummy-more-separable | yes |
| fig16-se-b1-toco | yes |
| table2-pa-top-ranked | yes |
| table3-pa-b1-classification | yes |
| table4-s2-se-b2-most-selected | yes |
| table5ab-preterm-term-classification | yes |
| table5cd-labor-nonlabor-classification | yes |
| table6-nonpregnant-one-toco-feature | yes |
| table7-nonpregnant-classification | yes |
| tpehgdb-pa-top-ranked, tpehgdb-se-most-selected, tpehgdb-table10-classification, tpehgdb-outperforms | in `reproduce_jager_2018_tpehgdb.ipynb` |

Files read, with their SHA-256 from SHA256SUMS.txt (each is checked again in the data check):

| File | SHA-256 |
|---|---|
EOF
cat hashes.md >> header.md
cat > tpehgdb.md <<'EOF'
## TPEHG DB claims

The four claims on the Term-Preterm EHG Database are tested in `reproduce_jager_2018_tpehgdb.ipynb`.
EOF
date -u
```

```
Thu Dec  3 03:20:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python -c "
import json; d=json.load(open('schemas/entry.schema.json')); print(json.dumps(d['properties'],indent=0)[:2500])"; grep -rn "physionet:" entries/*/entry.yaml | head -5
```

```
{
"schema_version": {
"const": 1
},
"name": {
"description": "Unique across the registry, and the name of the entry's directory.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
"maxLength": 100
},
"type": {
"enum": [
"orientation",
"reproduction",
"analysis"
]
},
"title": {
"type": "string",
"minLength": 1,
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "related\|uses_data" tools/entry.py | head -20
```

```
216:    # Datasets are related as <archive>:<id>/<version> (docs/archives.md); papers as doi:, entries as entry:.
218:            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
220:                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
716:    papers = {r["id"] for r in entry.get("related", []) if r["relation"] == "reproduces"}
718:                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
```

**Agent calls Bash**

```bash
sed -n 205,235p tools/entry.py; sed -n 705,740p tools/entry.py
```

```
locked_for = LOCK_VERSION.search(lock.read_text()[:2000])
        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
                         f"says {entry['python']}; run `tools/entry.py lock`")
        pinned = {re.split(r"[=<>!~\[ ]", line, maxsplit=1)[0].lower().replace("_", "-")
                  for line in lock.read_text().splitlines() if line and not line.startswith((" ", "#"))}
        for line in requirements.read_text().splitlines():
            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && cat > summary.md <<'EOF'
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| tpehgt-composition | dataset | partially reproduced |
| labor-split-counts | dataset | reproduced |
| fig5-6-example-spectrograms | dataset | reproduced |
| fig7-b1-peak-frequency | dataset | not reproduced |
| harmonics-b2-b3 | dataset | reproduced |
| table1-contraction-pa-b1 | dataset | not reproduced |
| table1-dummy-pa-b1 | dataset | not reproduced |
| table1-ratio-toco-s2 | dataset | not reproduced |
| fig13-dummy-above-contraction | dataset | partially reproduced |
| fig13-s1-strongest-dummy | dataset | reproduced |
| term-above-preterm-pa-b1 | dataset | partially reproduced (seed sensitive) |
| fig13-term-labor-drop | dataset | reproduced |
| fig15-nonpregnant-like-preterm | dataset | partially reproduced |
| fig15-dummy-more-separable | dataset | partially reproduced |
| fig16-se-b1-toco | dataset | not reproduced (assumption) |
| table2-pa-top-ranked | dataset | reproduced |
| table3-pa-b1-classification | dataset | not reproduced |
| table4-s2-se-b2-most-selected | dataset | not reproduced (assumption, seed sensitive) |
| table5ab-preterm-term-classification | dataset | not reproduced |
| table5cd-labor-nonlabor-classification | dataset | not reproduced |
| table6-nonpregnant-one-toco-feature | dataset | not reproduced |
| table7-nonpregnant-classification | dataset | reproduced (assumption) |
| tpehgdb-pa-top-ranked | elsewhere | not reproduced (assumption), second notebook |
| tpehgdb-se-most-selected | elsewhere | not reproduced (assumption, seed sensitive), second notebook |
| tpehgdb-table10-classification | elsewhere | reproduced (assumption), second notebook |
| tpehgdb-outperforms | elsewhere | not reproduced (assumption), second notebook |

How the analysis differs from the paper's. The filters, bands, spectra, sample entropy, labor
boundary, balancing, rankings, QDA and selection follow the Methods as the claims file and
`tpehgt.py` cite them. Where the paper is silent the choices are: SMOTE and ADASYN with five
neighbours, applied to the features of each task before ranking and cross-validation as the
paper's counts imply; the FFT over the interval without padding; a centred moving average of the
odd number of bins nearest 0.1 Hz; the univariate normal Bhattacharyya distance; stratified
folds; a ridge of 1e-9 times the mean variance in QDA; and, for undefined sample entropies,
their largest finite value. The labor boundary that gives the paper's counts is delivery at most
three weeks after recording.

The sample entropy tolerance r = 0.15 (O1) is the choice that matters. The paper gives the value
without saying what it is relative to. Read as 0.15 times the standard deviation of the segment,
the field's usual convention, the paper's own Table 6 subsets classify non-pregnant against
pregnant intervals with CA 43.52% to 92.86%, far from Table 7. Read as 0.15 in the units the
values are stored in, the same subsets give 98.96% to 100%, and 99.06% where the paper prints
99.06%; this is also the paper's literal statement. The outcomes therefore rest on the
digital-units reading, as an assumption, and every claim that uses sample entropy is shown under
both. Under that reading the non-pregnant records, stored with a gain of 13107 per mV against
819 per mV for the pregnant ones, get a tolerance 16 times smaller in mV, and their sample
entropies are high or undefined although the amplitudes of their band-limited signals are of the
same order as those of the pregnant records (Fig 16 cell). The separation of non-pregnant from
pregnant records by sample entropy then follows from the stored gain. This is a question for the
paper's authors.

What was found about the dataset. The files match the paper in records, intervals, weeks of
recording and delivery, sampling and the depositors' filter (order 4 band-pass, matched away
from the record edges), and the annotations share the clock of the TOCO signal. Two problems:
the interval positions of the five non-pregnant records are those of five term records, which
nothing in the files or the paper says; and the mean length of the non-pregnant dummy intervals
is 102.2 s, where the paper gives 92 s.
EOF
cat > header2.md <<'EOF'
# Jager et al. (2018): the claims on the TPEHG DB

This notebook tests the four claims of the paper on the Term-Preterm EHG Database (PhysioNet
[tpehgdb](https://physionet.org/content/tpehgdb/1.0.1/), version 1.0.1, doi:10.13026/C2FW2V),
which the paper analyses as published data (`data: elsewhere` in the claims file). The paper
cites the database by its PhysioBank address without a version; 1.0.1 is the only published
version and is pinned. Each record's header and signal file are checked against the version's
SHA256SUMS.txt (its SHA-256 is printed below). The main notebook, `reproduce_jager_2018.ipynb`,
holds the claims on PhysioNet tpehgt and the reasons for each choice of method.

The features are those of the main notebook (M4, M7, M9 of the claims file), computed on the
entire signals S1, S2 and S3 of each record. The sample entropy uses r = 0.15 in the units the
values are stored in, the reading the main notebook adopts as an assumption; the other reading,
r = 0.15 times the standard deviation, would take about 5 h on these records (timed below) and is
not run.

| Claim | Tested here |
|---|---|
| tpehgdb-pa-top-ranked | yes |
| tpehgdb-se-most-selected | yes |
| tpehgdb-table10-classification | yes |
| tpehgdb-outperforms | yes |
EOF
cat > summary2.md <<'EOF'
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| tpehgdb-pa-top-ranked | not reproduced (assumption) |
| tpehgdb-se-most-selected | not reproduced (assumption, seed sensitive) |
| tpehgdb-table10-classification | reproduced (assumption) |
| tpehgdb-outperforms | not reproduced (assumption) |

The records split into the paper's groups (19 preterm and 143 term early records, 19 and 119
later), and the selection keeps 22 and 33 features where the paper keeps 22 and 32. With ADASYN
applied before cross-validation, as the paper reports, the early records are classified with CA
and AUC near 100% and all records with CA about 95% and AUC about 99%. With ADASYN on the
training folds only, no preterm record is recognised, so these accuracies depend on synthetic
records built from the records they are tested on. The top-ranked single features are sample
entropies, not PA features as in the paper. All outcomes rest on the digital-units reading of
the sample entropy tolerance.
EOF
date -u
```

```
Thu Dec  3 03:21:35 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && . $TMPDIR/dev/bin/activate && python build_nb.py results1.json && python build_nb2.py results2.json && cd entries/jager-2018 && cat > requirements.in <<'EOF'
fsspec
aiohttp
requests
imbalanced-learn
ipykernel
matplotlib
numpy
pandas
scikit-learn
scipy
wfdb
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: jager-2018
type: reproduction
title: Preterm and term uterine records (Jager et al. 2018)
description: Tests the findings of Jager, Libensek and Gersak (2018) on PhysioNet tpehgt, the
  Term-Preterm EHG DataSet with Tocogram, which holds 26 uterine records of pregnant women and 5 of
  non-pregnant women with annotated contraction and dummy intervals. It recomputes the sample
  entropy, median frequency and peak amplitude features in four frequency bands, the group
  medians, rankings, feature selection and QDA classification of the paper, and tests the
  paper's four findings on the Term-Preterm EHG Database (PhysioNet tpehgdb) in a second notebook.
license: Apache-2.0
notebooks:
- path: reproduce_jager_2018.ipynb
  title: Reproducing Jager et al. (2018) on PhysioNet tpehgt
  runtime_minutes: 17
- path: reproduce_jager_2018_tpehgdb.ipynb
  title: Jager et al. (2018), the claims on the TPEHG DB
  runtime_minutes: 10
helpers:
- tpehgt.py
related:
- id: physionet:tpehgt/1.0.0
  relation: uses_data
- id: physionet:tpehgdb/1.0.1
  relation: uses_data
- id: doi:10.1371/journal.pone.0202125
  relation: reproduces
EOF
cd  && date -u && timeout 1200 python tools/entry.py lock entries/jager-2018 2>&1 | tail -5
```

```
93 cells
23 cells
Thu Dec  3 03:21:45 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q pyyaml jsonschema 2>&1 | tail -1; cd  && timeout 1200 python tools/entry.py lock entries/jager-2018 2>&1 | tail -5 && python tools/entry.py check entries/jager-2018 2>&1 | tail -20
```

```
wrote jager-2018/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Write**

```json
{
 "file_path": "entries/jager-2018/README.md",
 "content": "# Jager, Libenšek & Geršak (2018) on PhysioNet tpehgt\n\nTests the findings of [Jager et al. (2018)](https://doi.org/10.1371/journal.pone.0202125) on\n[PhysioNet tpehgt 1.0.0](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG\nDataSet with Tocogram: 13 preterm and 13 term uterine records of pregnant women and 5 records of\nnon-pregnant women, each with three EHG signals and a tocogram, and 253 annotated contraction and\ndummy intervals. The paper's four findings on the Term-Preterm EHG Database\n([PhysioNet tpehgdb 1.0.1](https://physionet.org/content/tpehgdb/1.0.1/)) are tested in a second\nnotebook.\n\n| Claim | Outcome |\n|---|---|\n| Counts of records and intervals, weeks, interval lengths | Partially reproduced |\n| Split into labor and nonlabor groups (35, 12, 41, 12) | Reproduced |\n| Maternal heart activity in two example spectrograms | Reproduced |\n| B1 peak of term nonlabor contractions from 1.2 to 1.5 Hz | Not reproduced |\n| B2 and B3 peaks are harmonics of the B1 peak | Reproduced |\n| Table 1 medians of PA in B1, contraction intervals | Not reproduced |\n| Table 1 medians of PA in B1, dummy intervals | Not reproduced |\n| Term to preterm ratios highest in TOCO, then S2 | Not reproduced |\n| PA in B1 higher for dummy than contraction intervals in EHG | Partially reproduced |\n| PA in B1 strongest in S1 for dummy intervals | Reproduced |\n| PA in B1 higher for term than preterm (t-test) | Partially reproduced (seed sensitive) |\n| PA in B1 drops for term labor | Reproduced |\n| Non-pregnant PA in B1 like preterm | Partially reproduced |\n| Dummy intervals more separable than contraction intervals | Partially reproduced |\n| Sample entropy in B1 of TOCO (Fig 16) | Not reproduced (assumption) |\n| PA features rank highest (Table 2) | Reproduced |\n| QDA on PA in B1 (Table 3) | Not reproduced |\n| S2 sample entropy in B2 most selected (Table 4) | Not reproduced (assumption, seed sensitive) |\n| Preterm against term classification (Table 5A, 5B) | Not reproduced |\n| Labor against nonlabor classification (Table 5C, 5D) | Not reproduced |\n| One TOCO sample entropy separates non-pregnant records (Table 6) | Not reproduced |\n| Non-pregnant against pregnant classification near 100% (Table 7) | Reproduced (assumption) |\n| TPEHG DB: PA features rank highest | Not reproduced (assumption) |\n| TPEHG DB: sample entropies most selected | Not reproduced (assumption, seed sensitive) |\n| TPEHG DB: classification of Table 10 | Reproduced (assumption) |\n| TPEHG DB: better than other published methods | Not reproduced (assumption) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper gives the sample entropy tolerance as r = 0.15 without saying what it is relative to.\nTaken in the units the values are stored in, it reproduces the paper's separation of\nnon-pregnant from pregnant records; taken as 0.15 times the standard deviation, it does not. The\noutcomes marked \"assumption\" rest on the first reading. Under it the separation follows from\nthe 16-fold difference in stored gain between the non-pregnant and the pregnant records, a\nquestion for the paper's authors. The attempt record, with the reasons and the differences from\nthe paper's method, is [`attempts/jager-2018-01.yaml`](../../attempts/jager-2018-01.yaml).\n\nChecks made on the data: every file against SHA256SUMS.txt; counts of records, intervals and\nweeks against the paper; units, gains and ranges of every channel; the depositors' filtered\nchannels against a zero-phase Butterworth band-pass of order 4 and 2; the clock of the\nannotations, from the TOCO contrast between contraction and dummy intervals with the annotations\nshifted in time; and recordings deposited twice. The data problems found are that the interval\npositions of the five non-pregnant records are copied from five term records, and that the mean\nlength of the non-pregnant dummy intervals is 102 s, not 92 s.\n\n- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 17 minutes, most of it the\n  200-run feature selection of Tables 4 and 6 under two readings and five seeds.\n- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 10 minutes, most of it\n  reading the 300 records and computing their sample entropies.\n- `tpehgt.py`: reading both databases, the filters and features, the Bhattacharyya criterion,\n  SMOTE and ADASYN, QDA with repeated cross-validation, and the feature selection.\n"
}
```

```
File created successfully at: entries/jager-2018/README.md (file state is current in your context — no need to Read it back)
```

**Agent**

Entry files written and locked; `check` passes. Running `entry.py all` now (both notebooks, about 27 min).

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/jager-2018 2>&1 | grep -v "WARNING\|TCP" | tail -15; date -u
```

```
Thu Dec  3 03:22:13 UTC 2026
Installed kernelspec registry-jager-2018 in executed/jager-2018/.venv/share/jupyter/kernels/registry-jager-2018
0 error(s)
pass  reproduce_jager_2018.ipynb  (952 s)
pass  reproduce_jager_2018_tpehgdb.ipynb  (588 s)
Thu Dec  3 03:48:04 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat,os,difflib
def outs(p):
    nb=nbformat.read(p,4); r=[]
    for c in nb.cells:
        if c.cell_type!='code': continue
        t=''.join(o.get('text','') for o in c.get('outputs',[]) if o.output_type=='stream')
        r.append((c.source[:60],t))
    return r
base='executed/jager-2018/'
for dev,ex in [('out_full.ipynb','reproduce_jager_2018.ipynb'),('out2.ipynb','reproduce_jager_2018_tpehgdb.ipynb')]:
    a=outs(os.environ['TMPDIR']+'/'+dev); b=outs(base+ex)
    da={s:t for s,t in a}
    for s,t in b:
        if s in da and da[s]!=t:
            d=[l for l in difflib.unified_diff(da[s].splitlines(),t.splitlines(),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
            print('== DIFF in',repr(s)); print('\n'.join(d[:40]))
        elif s not in da: print('== NEW cell', repr(s)); print(t[:3000])
EOF
```

```
== DIFF in 'import time\nimport warnings\nimport zlib\n\nimport matplotlib.p'
-31 records of PhysioNet tpehgt 1.0.0 read in 7 s
+31 records of PhysioNet tpehgt 1.0.0 read in 8 s
== DIFF in 'for name, F in [("main", feat)] + list(variants.items()):\n  '
-main: TOCO conditions (contraction drop, contraction above preterm, dummy drop, dummy above preterm): [np.True_, np.True_, np.True_, np.True_]
-order 2 (O2 b): TOCO conditions (contraction drop, contraction above preterm, dummy drop, dummy above preterm): [np.True_, np.True_, np.True_, np.True_]
-FFT padded to 2^k (O3): TOCO conditions (contraction drop, contraction above preterm, dummy drop, dummy above preterm): [np.True_, np.True_, np.True_, np.True_]
-stored filtered channel: TOCO conditions (contraction drop, contraction above preterm, dummy drop, dummy above preterm): [np.True_, np.True_, np.True_, np.True_]
+main: EHG pairs with dummy above contraction 11 of 12; TOCO dummy/contraction ratios {'preterm nonlabor': 0.576, 'preterm labor': 0.757, 'term nonlabor': 0.842, 'term labor': 1.248}; all within 0.58 to 1.61: False
+order 2 (O2 b): EHG pairs with dummy above contraction 11 of 12; TOCO dummy/contraction ratios {'preterm nonlabor': 0.586, 'preterm labor': 0.697, 'term nonlabor': 0.977, 'term labor': 1.284}; all within 0.58 to 1.61: True
+FFT padded to 2^k (O3): EHG pairs with dummy above contraction 11 of 12; TOCO dummy/contraction ratios {'preterm nonlabor': 0.631, 'preterm labor': 0.74, 'term nonlabor': 0.843, 'term labor': 1.245}; all within 0.58 to 1.61: True
+stored filtered channel: EHG pairs with dummy above contraction 11 of 12; TOCO dummy/contraction ratios {'preterm nonlabor': 0.682, 'preterm labor': 0.736, 'term nonlabor': 0.896, 'term labor': 1.149}; all within 0.58 to 1.61: True
-contraction, main reading: term labor / term nonlabor median {'S1': 0.9, 'S2': 0.77, 'S3': 0.66, 'TOCO': 0.13}
-  preterm labor / preterm nonlabor {'S1': 1.63, 'S2': 1.74, 'S3': 2.44, 'TOCO': 1.26}
-  term nonlabor highe
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('build_nb.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''print(pd.DataFrame(summary).to_string(index=False))
\'\'\', ["claim:table3-pa-b1-classification"])''','''print(pd.DataFrame(summary).to_string(index=False))
print("\\\\nrange over the five seeds:")
print(t3.groupby(["task", "type", "signals"], sort=False)[["CA", "AUC_pooled", "Se", "Sp"]].agg(["min", "max"]).round(2).to_string())
\'\'\', ["claim:table3-pa-b1-classification"])''')
rng='''
print("\\\\nrange over the five seeds:")
print(%s.groupby(["reading", "features from", "task", "type", "signals"])[["CA", "AUC_pooled"]].agg(["min", "max"]).round(2).to_string())'''
rep('''print(judge5(c5ab, "pt").to_string(index=False))''','''print(judge5(c5ab, "pt").to_string(index=False))'''+rng%'c5ab')
rep('''print(judge5(c5cd, "ln").to_string(index=False))''','''print(judge5(c5cd, "ln").to_string(index=False))'''+rng%'c5cd')
rep('''print(j7.round(2).to_string(index=False))''','''print(j7.round(2).to_string(index=False))'''+rng%'c7')
open('build_nb.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate && python build_nb.py results1.json && cd  && python tools/entry.py check entries/jager-2018 | tail -2 && date -u
```

```
93 cells
0 error(s)
Thu Dec  3 03:48:44 UTC 2026
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/jager-2018 2>&1 | grep -v "WARNING\|TCP" | tail -5; date -u
```

```
Thu Dec  3 03:48:49 UTC 2026
Installed kernelspec registry-jager-2018 in executed/jager-2018/.venv/share/jupyter/kernels/registry-jager-2018
0 error(s)
pass  reproduce_jager_2018.ipynb  (950 s)
pass  reproduce_jager_2018_tpehgdb.ipynb  (595 s)
Thu Dec  3 04:14:46 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/jager-2018/reproduce_jager_2018.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'range over the five seeds:' in c.source:
        t=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
        print(t[t.index('range over the five seeds'):][:4000]); print('=======')
EOF
```

```
range over the five seeds:
                         min       max
type        signal                    
contraction S2      0.007563  0.011446
            S3      0.008042  0.010669
            TOCO    0.000115  0.000177
dummy       S2      0.000017  0.000023
            S3      0.000002  0.000003
            TOCO    0.000007  0.000007

=======
range over the five seeds:
                                 CA        AUC_pooled            Se            Sp       
                                min    max        min    max    min    max    min    max
task     type        signals                                                            
nonlabor contraction S2       58.50  59.59      55.23  61.01  87.72  89.92  29.27  29.27
                     TOCO     66.87  68.09      73.38  76.14  94.23  96.50  39.51  40.08
                     S2+TOCO  65.49  65.98      67.90  71.26  91.95  92.60  38.94  39.51
         dummy       S2       69.72  70.12      74.68  77.22  92.52  92.68  46.91  47.56
                     TOCO     73.13  73.50      74.72  76.53  94.80  95.69  51.30  51.54
[... 94 more lines not kept]
```

**Agent**

Re-run passed with the seed ranges printed. Writing the attempt record.

**Agent calls Bash**

```bash
mkdir -p /tmp/claude && cat > /tmp/claude/attempt.py <<'PYEOF'
import yaml
NB1 = "reproduce_jager_2018.ipynb"
NB2 = "reproduce_jager_2018_tpehgdb.ipynb"
O1_DEV = ("The paper gives the sample entropy tolerance as r = 0.15 (Methods, Sample entropy, \"m = 3 and "
          "r = 0.15 ... adopted from the previous study\") without saying what it is relative to (O1). Three "
          "readings were run; r = 0.15 mV gives 0 for every interval. The outcome rests on r = 0.15 in the units "
          "the values are stored in (0.15/819 mV for pregnant, 0.15/13107 mV for non-pregnant records), an "
          "assumption; it is the paper's literal statement, and with it the paper's own Table 6 subsets give the "
          "accuracies of Table 7. Results under r = 0.15 times the segment's SD are shown beside it.")
SMOTE_DEV = ("SMOTE with five neighbours (O5, a standard choice), applied to the features of the task before "
             "ranking and cross-validation, as the balanced counts printed in the paper imply (M6).")
QDA_DEV = ("QDA with a ridge of 1e-9 times the mean variance on each class covariance, for numerical stability "
           "only; stratified folds (standard choices).")
UNDEF_DEV = ("Undefined sample entropies (no match of length m + 1, only in non-pregnant EHG intervals under the "
             "digital-units reading) are set to their largest finite value, ln(K (K - 1) / 2), a standard choice.")

outcomes = [
 dict(claim="tpehgt-composition", outcome="partially_reproduced", output="claim:tpehgt-composition",
      measured=[13, 13, 5, 47, 47, 53, 53, 53, 30.19, 33.69, 38.08, 81.93, 88.12, 83.02, 88.53, 102.22],
      notes="15 of the 16 values hold. Record and interval counts are exact; mean recording week 30.19 (SD 2.76), mean "
            "delivery weeks 33.69 (SD 1.97) and 38.08 (SD 1.04), as printed. Mean lengths of preterm and term "
            "contraction and dummy intervals are 81.9, 88.1, 83.0 and 88.5 s. The 53 non-pregnant dummy intervals "
            "have a mean length of 102.2 s (SD 36.7), outside 92 +- 9.2 s; their positions are copied from term "
            "records (findings 1 and 2)."),
 dict(claim="labor-split-counts", outcome="reproduced", output="claim:labor-split-counts", measured=[35, 12, 41, 12],
      notes="With labor as delivery at most three weeks after recording, the intervals of each type split into 35, "
            "12, 41 and 12. With less than three weeks, the term groups are 46 and 7 (tpehgt_t002, recorded in week "
            "34, delivered in week 37, moves to nonlabor).",
      deviations=["The paper's \"boundary of three weeks\" (Results, Characterization, paragraphs 1 and 2) is read as "
                  "delivery at most three weeks after recording, the reading of O4 that gives the paper's counts; the "
                  "other reading is shown."]),
 dict(claim="fig5-6-example-spectrograms", outcome="reproduced", output="claim:fig5-6-example-spectrograms",
      notes="Fraction of time-averaged 0.08 to 5 Hz power in B1, tpehgt_t011 against tpehgt_p006, S3 0.113 against "
            "0.038 (ratio 2.99) and TOCO 0.146 against 0.043 (3.38) with the order 4 filter; 3.13 and 3.43 with order "
            "2. PA in B1 of the entire signal, S3 0.102 against 0.032 and TOCO 0.276 against 0.007.",
      deviations=["The spectrogram overlap (75%) is a standard choice; the Methods give the 256-sample Hanning window "
                  "and the filter."]),
 dict(claim="fig7-b1-peak-frequency", outcome="not_reproduced", output="claim:fig7-b1-peak-frequency",
      measured=[1.014, 1.439],
      notes="123 values (41 term nonlabor contraction intervals in S2, S3 and TOCO, 10 records). Reading (a), 10th to "
            "90th percentile, 1.014 to 1.439 Hz; reading (b), minimum to maximum, 1.000 to 1.871 Hz; median 1.302 Hz. "
            "Neither lies within 1.08 to 1.65 Hz; 24 values lie below 1.08 Hz, most at the 1.0 Hz band edge, and 2 "
            "above 1.65 Hz. The upper end of (a) is within 1.5 +- 0.15 Hz."),
 dict(claim="harmonics-b2-b3", outcome="reproduced", output="claim:harmonics-b2-b3",
      measured=0.524,
      notes="Both harmonics matched within 0.1 Hz in 44 of 84 term nonlabor intervals of S2 and S3 with PA in B1 at or "
            "above their group median (0.333 to 0.714 by signal and type). The same rule gives 21 of 72 (0.292) in "
            "preterm nonlabor intervals."),
 dict(claim="table1-contraction-pa-b1", outcome="not_reproduced", output="claim:table1-contraction-pa-b1",
      measured=[0.032, 0.016, 0.017, 0.022, 0.052, 0.027, 0.042, 0.027, 0.051, 0.029, 0.049, 0.103, 0.046, 0.022, 0.032, 0.013],
      notes="4 of 16 medians within 10% (main reading), 5 with filter order 2, 3 with zero padding, 4 with the "
            "depositors' filtered channel; in no reading is the group order as printed in all four signals. TOCO term "
            "nonlabor is the highest group (0.103 against 0.123) and term labor the lowest (0.013, as printed).",
      deviations=["The FFT length (O3) is the interval length; zero padding to a power of two is a variant. The moving "
                  "average spans the odd number of bins nearest 0.1 Hz, centred (standard choice)."]),
 dict(claim="table1-dummy-pa-b1", outcome="not_reproduced", output="claim:table1-dummy-pa-b1",
      measured=[0.132, 0.024, 0.055, 0.012, 0.182, 0.024, 0.060, 0.021, 0.289, 0.085, 0.208, 0.086, 0.581, 0.050, 0.214, 0.017],
      notes="5 of 16 medians within 10% (main reading), 8 with filter order 2, 7 with zero padding, 5 with the "
            "depositors' filtered channel; the group order is not as printed in all signals in any reading. S1 term "
            "labor 0.581 against 0.328, S3 term nonlabor 0.208 against 0.132.",
      deviations=["As for table1-contraction-pa-b1."]),
 dict(claim="table1-ratio-toco-s2", outcome="not_reproduced", output="claim:table1-ratio-toco-s2",
      measured=[4.766, 1.854, 6.964, 3.502, 3.772, 1.067, 4.195, 3.502],
      notes="TOCO has the largest ratio in all four comparisons, but S2 is second only in one (dummy, ratio to the "
            "larger preterm median); S3 is second in the other three. One of eight values within 10% (S2, dummy, "
            "maximum ratio, 3.50 against 3.31). With filter order 2 the order holds in three of four."),
 dict(claim="fig13-dummy-above-contraction", outcome="partially_reproduced", output="claim:fig13-dummy-above-contraction",
      notes="Dummy above contraction in 11 of 12 group and EHG signal pairs (S2 preterm labor, ratio 0.88, is the "
            "exception), in every reading. TOCO dummy to contraction ratios 0.576, 0.757, 0.842 and 1.248 (main "
            "reading), one just below 0.58; within 0.58 to 1.61 in the three variants."),
 dict(claim="fig13-s1-strongest-dummy", outcome="reproduced", output="claim:fig13-s1-strongest-dummy",
      notes="S1 has the highest dummy median in all four groups (0.132, 0.182, 0.289, 0.581) in every reading."),
 dict(claim="term-above-preterm-pa-b1", outcome="partially_reproduced", output="claim:term-above-preterm-pa-b1",
      seed_sensitive=True,
      notes="Term mean above preterm mean in all six cases. Under the claim's seed p < 0.01 in four (TOCO contraction "
            "p = 0.0001; S2, S3 and TOCO dummy p from 2e-06 to 2.3e-05); S2 and S3 contraction give 0.0114 and 0.0107. "
            "Over the five seeds those two range 0.0076 to 0.0114 and 0.0080 to 0.0107, and all six hold under the "
            "other four seeds. Unbalanced 47 against 53, p = 0.015 and 0.016. The paper prints p <= 1e-3 for S2 "
            "contraction and 0.002 for S3 contraction.",
      deviations=[SMOTE_DEV, "The level 0.01 is the claims file's choice; the paper names none."]),
 dict(claim="fig13-term-labor-drop", outcome="reproduced", output="claim:fig13-term-labor-drop",
      notes="TOCO term labor median below half the term nonlabor median for contraction (0.13) and dummy (0.19) "
            "intervals, and term nonlabor TOCO above both preterm medians, in every reading. In S2 and S3 term labor "
            "is 0.77 and 0.66 of term nonlabor (contraction) and 0.59 and 1.03 (dummy), so the drop is absent in S3 "
            "dummy, as in Table 1."),
 dict(claim="fig15-nonpregnant-like-preterm", outcome="partially_reproduced", output="claim:fig15-nonpregnant-like-preterm",
      notes="Under each reading the non-pregnant median is closer to the preterm than to the term median in S1, S2 "
            "and S3, and closer to term in TOCO (non-pregnant 0.061; preterm and term 0.022 and 0.081 for "
            "contraction, 0.016 and 0.044 for dummy, 0.018 and 0.064 pooled)."),
 dict(claim="fig15-dummy-more-separable", outcome="partially_reproduced", output="claim:fig15-dummy-more-separable",
      measured=[0.525, 0.442, 0.680, 0.822, 0.537, 1.058],
      notes="Dummy above contraction for S2 (0.822 against 0.525), S3 (0.537 against 0.442) and TOCO (1.058 against "
            "0.680), not for S1 (0.109 against 0.474), under all five seeds (ranges, contraction S2 0.509 to 0.552, "
            "dummy S2 0.713 to 0.822, dummy TOCO 1.008 to 1.060). None of the six Table 2 values is within 10%; the "
            "measured ones are 2.5 to 8.2 times the printed ones.",
      deviations=[SMOTE_DEV, "The Bhattacharyya criterion is the univariate normal Bhattacharyya distance (O8); the "
                  "paper gives no formula."]),
 dict(claim="fig16-se-b1-toco", outcome="not_reproduced", output="claim:fig16-se-b1-toco", assumed=True,
      notes="Digital-units reading, (ii) and (iii) hold: non-pregnant TOCO median 1.230 above pregnant TOCO medians "
            "(0.286 to 0.314), and TOCO below S1, S2 and S3 in every pregnant group. (i) fails: non-pregnant EHG "
            "medians are higher (S1 13.86, S2 2.20, S3 3.14), since the sample entropy is undefined in 39, 20 and 26 "
            "of the 53 intervals. With r = 0.15 SD, (i) and (ii) hold (TOCO 0.689 against EHG at most 0.498) and "
            "(iii) holds in one group of four, which would be partially reproduced. With r = 0.15 mV every value is 0.",
      deviations=[O1_DEV, UNDEF_DEV]),
 dict(claim="table2-pa-top-ranked", outcome="reproduced", output="claim:table2-pa-top-ranked",
      notes="The three top-ranked features are PA features in all four rankings, under both sample entropy readings "
            "and all five seeds. S2 PA in B2 ranks first in three of four under the claim's seed (four under one "
            "other seed with r = 0.15 SD).",
      deviations=[SMOTE_DEV, "Univariate normal Bhattacharyya distance (O8)."]),
 dict(claim="table3-pa-b1-classification", outcome="not_reproduced", output="claim:table3-pa-b1-classification",
      measured=[59.59, 68.09, 65.77, 69.96, 73.50, 78.50, 79.43, 93.58, 63.41, 60.79, 63.71, 64.21, 67.99, 68.52, 72.30, 62.91],
      notes="10 of 12 CA values within 10% under every seed; S2 with TOCO contraction gives 65.77% (nonlabor, against "
            "75.61%; 65.49 to 65.98 over seeds) and 64.21% (all, against 74.53%; 63.05 to 64.21). Nonlabor dummy S2 "
            "and TOCO, CA 78.50% (78.50 to 79.02), Se 93.6%, Sp 63.4%, AUC 79.43% (79.43 to 81.67), within "
            "tolerance and above contraction. Over all intervals dummy CA 72.30% exceeds contraction CA 64.21%, the "
            "reverse of the paper, and contraction AUC is 62.91% (62.91 to 65.04) against 76.82%. AUC is the pooled "
            "reading (O7 a); per-fold AUC is 0.2 to 2.4 points higher. Se and Sp with preterm positive (O6 a).",
      deviations=[SMOTE_DEV, QDA_DEV]),
 dict(claim="table4-s2-se-b2-most-selected", outcome="not_reproduced", output="claim:table4-s2-se-b2-most-selected",
      assumed=True, seed_sensitive=True,
      notes="Digital-units reading, claim's seed: S2 SE in B2 selected in 7 of 8 tasks, first or second in 2 (4 "
            "needed); S2 SE in B3 selected in 8 and first or second in 5. Other four seeds: S2 SE in B2 selected in 8 "
            "and among the most often selected, first or second in 2 or 3, which is partially reproduced. With r = "
            "0.15 SD it is selected in 6 to 8 tasks and never first or second; under the claim's seed it ties as most "
            "often selected (7), which would be partially reproduced.",
      deviations=[O1_DEV, SMOTE_DEV, QDA_DEV,
                  "Selection (M9) as the Methods describe it; the holdout is stratified, the SFS adds features over the "
                  "entire set, a run's subset ends at its minimum cross-validation error, and the final features are the "
                  "most frequent, ranked by frequency (Methods, Assessing separability, paragraphs 2 and 3)."]),
 dict(claim="table5ab-preterm-term-classification", outcome="not_reproduced", output="claim:table5ab-preterm-term-classification",
      measured=[77.20, 88.72, 85.06, 94.45, 77.83, 81.68, 84.47, 93.28],
      notes="At most 4 of 8 values within 10% under any feature reading, sample entropy reading and seed. Digital "
            "units, Table 4 subsets, CA 77.20 to 78.24, 85.06 to 86.01, 77.45 to 79.06 and 83.36 to 85.66 over seeds; "
            "selection rerun 87.70 to 89.37, 88.36 to 90.31, 86.04 to 88.14 and 87.48 to 89.50. Dummy CA exceeds "
            "contraction CA in both signal pairs with the Table 4 subsets (7.86 and 6.64 points) and with the rerun "
            "under the claim's seed (2.36 and 2.30). With r = 0.15 SD at most 4 values hold as well, so the outcome "
            "does not depend on the reading.",
      deviations=[O1_DEV, SMOTE_DEV, QDA_DEV]),
 dict(claim="table5cd-labor-nonlabor-classification", outcome="not_reproduced", output="claim:table5cd-labor-nonlabor-classification",
      measured=[87.48, 95.11, 92.37, 97.58, 84.34, 92.09, 86.78, 94.66],
      notes="4 of 8 values within 10% under every reading and seed. CA is within tolerance or close (Table 4 subsets "
            "87.48, 92.37, 84.34, 86.78; rerun 94.63, 96.40, 95.53, 93.77), but AUC is higher than printed (S2 and "
            "S3 contraction 95.11 and 99.28 against 87.79). Dummy CA exceeds contraction CA for S2 and S3 (4.89 and "
            "1.78 points). With r = 0.15 SD 4 values hold as well.",
      deviations=[O1_DEV, SMOTE_DEV, QDA_DEV]),
 dict(claim="table6-nonpregnant-one-toco-feature", outcome="not_reproduced", output="claim:table6-nonpregnant-one-toco-feature",
      measured=[2, 2, 3, 2],
      notes="Digital units: with S2 and TOCO a single TOCO sample entropy is kept in three of four tasks, but in B1, "
            "and 17 features against term contraction intervals; with S2 and S3, 2, 2, 3 and 2 features against 6, 3, "
            "5 and 2 (two within one), the same under all seeds but one (2, 2, 3, 3). With r = 0.15 SD, 9 to 15 "
            "features in every task. Sample entropies are selected in all eight tasks under both readings. Both "
            "readings give the same outcome.",
      deviations=[O1_DEV, UNDEF_DEV, "The 53 term intervals are not balanced; preterm intervals are raised from 47 to 53 "
                  "by SMOTE (M6)."]),
 dict(claim="table7-nonpregnant-classification", outcome="reproduced", output="claim:table7-nonpregnant-classification",
      assumed=True, measured=[99.06, 99.28, 98.96],
      notes="Digital units: all eight CA values at least 98% with the Table 6 subsets (lowest 98.96%) and with the "
            "rerun (lowest 99.06%), under all five seeds. Non-pregnant against preterm contraction, S2 and S3, Table 6 "
            "subset, CA 99.06% under every seed and AUC 99.06 to 99.28% (printed 99.06% and 99.78%). With r = 0.15 SD "
            "the Table 6 subsets give 43.52% to 93.05% and the rerun 95.82% to 99.97%, three of eight at least 98% "
            "under the claim's seed, which would not reproduce the claim.",
      deviations=[O1_DEV, UNDEF_DEV, QDA_DEV, "Features as O9 (a), the subsets printed in Table 6, first; the rerun (b) "
                  "is shown beside them."]),
 dict(claim="tpehgdb-pa-top-ranked", outcome="not_reproduced", notebook=NB2, output="claim:tpehgdb-pa-top-ranked",
      assumed=True, measured=[0.530, 0.170],
      notes="The top-ranked feature is a sample entropy in both tasks under all five seeds (S3 SE in B3, 0.579, early; "
            "S1 SE in B3, 0.781, all). The first PA feature ranks 3rd to 5th; the top six for all records hold one PA "
            "feature. S1 PA in B2 (all) is 0.484 to 0.532 over seeds against 0.222; S3 PA in B2 (early) 0.121 to "
            "0.195 against 0.083. ADASYN gives 140 preterm against 143 term (early) and 267 against 262 (all), where "
            "the paper reports 140 and 256.",
      deviations=["Sample entropy with r = 0.15 in stored units only; r = 0.15 SD would take an estimated 5.3 h on "
                  "these records (1.8 h with three processes), over the notebook limit, and was not run.",
                  "ADASYN with five neighbours, before ranking (M6, O5)."]),
 dict(claim="tpehgdb-se-most-selected", outcome="not_reproduced", notebook=NB2, output="claim:tpehgdb-se-most-selected",
      assumed=True, seed_sensitive=True, measured=[22, 33],
      notes="Claim's seed: first selected feature S3 SE in B3 in both tasks, but sample entropies are 2 (early) and 4 "
            "(all) of the eight top-ranked; at least 4 are needed in both. Both tasks hold only under the seed plus "
            "3000. Features kept, 22 (early) and 33 (all; 32 under one seed), against 22 and 32. Sample entropies and "
            "median frequencies are kept equally often (8 and 8, 12 and 12).",
      deviations=["Sample entropy with r = 0.15 in stored units only (see tpehgdb-pa-top-ranked).",
                  "ADASYN with five neighbours before selection (M6, O5)."]),
 dict(claim="tpehgdb-table10-classification", outcome="reproduced", notebook=NB2, output="claim:tpehgdb-table10-classification",
      assumed=True, measured=[99.96, 100.0, 100.0, 100.0, 94.42, 98.85, 94.60, 98.98],
      notes="ADASYN before cross-validation, paper's features: early CA 99.96% and 100.00% (5- and 10-fold), AUC "
            "100%; all records CA 94.42% and 94.60%, AUC 98.85% and 98.98%. All eight values within tolerance under "
            "both feature readings and all five seeds (all records CA 94.42 to 95.67%, AUC 98.81 to 99.33%). With "
            "ADASYN on the training folds only, Se 0% and AUC 48.6 to 50.0% in both tasks: the early preterm class "
            "(19 real records) has a covariance of rank 18 in 22 features, so the result before cross-validation "
            "depends on synthetic records built from the test records.",
      deviations=["Sample entropy with r = 0.15 in stored units only (see tpehgdb-pa-top-ranked).",
                  "ADASYN applied to the whole set before cross-validation, as the paper's counts imply; inside the "
                  "training folds as a variant.", QDA_DEV]),
 dict(claim="tpehgdb-outperforms", outcome="not_reproduced", notebook=NB2, output="claim:tpehgdb-outperforms",
      assumed=True, measured=[94.60, 98.98, 100.0],
      notes="All records, 10-fold, CA 94.60% and AUC 98.98% under the claim's seed, below 96.25% and 99%; CA is at "
            "most 95.67% over seeds and feature readings. Early records CA 100.00%, above 97%.",
      deviations=["Depends on tpehgdb-table10-classification; other methods are not rerun."]),
]
for o in outcomes:
    o.setdefault("notebook", NB1)
    order = ["claim", "outcome", "notebook", "output", "measured", "assumed", "seed_sensitive", "notes", "deviations"]
for i, o in enumerate(outcomes):
    outcomes[i] = {k: o[k] for k in ["claim", "outcome", "notebook", "output", "measured", "assumed", "seed_sensitive", "notes", "deviations"] if k in o}

findings = [
 dict(kind="selection_undocumented", about="data", severity="minor", notebook=NB1, output="finding-nonpregnant-intervals-copied",
      statement="The interval boundaries of the five non-pregnant records are those of five term records "
                "(tpehgt_n001 those of tpehgt_t002, n002 of t003, n003 of t008, n004 of t009, n005 of t013; 12 to 22 "
                "of 20 to 22 boundaries each), contraction and dummy intervals of the term record alike, all marked as "
                "dummy. The paper says the non-pregnant dummy intervals were annotated, and nothing in the files says "
                "that their positions were copied."),
 dict(kind="other", about="data", severity="minor", notebook=NB1, output="claim:tpehgt-composition",
      statement="The mean length of the 53 non-pregnant dummy intervals in the files is 102.2 s (SD 36.7 s); the paper "
                "gives 92 s (SD 37 s). The other interval lengths, counts and weeks match the paper."),
 dict(kind="methods_unavailable", about="paper",
      statement="The sample entropy tolerance is given as r = 0.15 without saying whether it is in mV, in the stored "
                "digital units, or relative to the segment's standard deviation. In the deposited files the "
                "non-pregnant records have a gain of 13107 per mV and the pregnant ones 819 per mV. With r = 0.15 "
                "digital units the paper's Table 6 subsets give the accuracies of Table 7 (99.06% where it prints "
                "99.06%, 100% with one TOCO sample entropy), but the tolerance in mV is then 16 times smaller for the "
                "non-pregnant records, whose band-limited amplitudes are of the same order, so the separation follows "
                "from the stored gain; with r = 0.15 SD the same subsets give 43.52% to 92.86%. Question for the "
                "authors: which units did the sample entropy use, and were the non-pregnant records processed at the "
                "gain of the deposited files?"),
 dict(kind="other", about="paper",
      statement="SMOTE and ADASYN were applied to the whole set before ranking and cross-validation, as the balanced "
                "counts the paper reports imply, so synthetic records built from a test record are in its training "
                "folds. On the TPEHG DB the early-record accuracy of about 100% holds this way, and with ADASYN on the "
                "training folds only QDA recognises no preterm record (Se 0%), since the 19 real early preterm "
                "records give a singular covariance in 22 features. Question for the authors: were the classifiers "
                "evaluated with balancing inside the training folds?"),
 dict(kind="methods_unavailable", about="paper",
      statement="The spectrum (FFT length, form of the 0.1 Hz moving average) and the formula of the Bhattacharyya "
                "criterion are not given. Under the readings run here the Table 1 medians of PA in B1 match in 3 to 8 "
                "of 16 cells and the Table 2 criterion values are 2.5 to 8.2 times those printed. Question for the "
                "authors: what FFT length, smoothing and Bhattacharyya formula were used?"),
]

rec = {
 "schema_version": 3,
 "id": "jager-2018-01",
 "datasets": [{"archive": "physionet", "id": "tpehgt", "version": "1.0.0", "doi": "10.13026/c2166r", "relation": "primary"}],
 "paper": "doi:10.1371/journal.pone.0202125",
 "date": "2026-12-03",
 "entry": "jager-2018",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions",
                           "url": "https://github.com/encorescience/encore-registry/actions/runs/47016642739"}},
 "inputs": [{"what": "The Term-Preterm EHG Database, 300 records, read for the four claims the paper makes on it "
                     "(data elsewhere); each record's header and signal file checked against the version's "
                     "SHA256SUMS.txt.",
             "source": "PhysioNet tpehgdb 1.0.1, doi:10.13026/C2FW2V"}],
 "outcomes": outcomes,
 "findings": findings,
}
s = yaml.safe_dump(rec, sort_keys=False, width=110, allow_unicode=True)
open("attempts/jager-2018-01.yaml", "w").write(s)
PYEOF
cd $TMPDIR && . dev/bin/activate && python /tmp/claude/attempt.py && cd  && python tools/entry.py check entries/jager-2018 2>&1 | tail -15; grep -n ": .*: " attempts/jager-2018-01.yaml | grep -v "^\s*[0-9]*:\s*-\? *[a-z_]*: '" | head
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
s=open('attempt.py').read()
a='per-fold AUC is 0.2 to 2.4 points higher'; assert a in s
s=s.replace(a,'per-fold AUC differs from it by -0.4 to +2.7 points')
a='S3 PA in B2 (early) 0.121 to "\n            "0.195 against 0.083'; assert a in s
s=s.replace(a,'S3 PA in B2 (early) 0.163 to "\n            "0.190 against 0.083')
open('attempt.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python /tmp/claude/attempt.py && cd  && python - <<'EOF'
import yaml, json, jsonschema
rec=yaml.safe_load(open('attempts/jager-2018-01.yaml'))
jsonschema.validate(rec, json.load(open('schemas/attempt.schema.json'))); print('schema ok', len(rec['outcomes']))
c=yaml.safe_load(open('claims/jager-2018.yaml')); print(set(x['id'] for x in c['claims'])^set(o['claim'] for o in rec['outcomes']))
EOF
grep -rn "attempts" tools/entry.py | head -5; date -u
```

```
schema ok 26
set()
251:    # Claims and attempts that go with this entry.
267:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
269:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
275:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
284:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
Thu Dec  3 04:16:28 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/jager-2018 2>&1 | tail -5; python tools/entry.py all entries/jager-2018 2>&1 | grep -v "WARNING\|TCP" | tail -4; python tools/entry.py handover entries/jager-2018 2>&1 | tail -3; ls executed/jager-2018/handover/
```

```
0 error(s)
0 error(s)
pass  reproduce_jager_2018.ipynb  (950 s, reused)
pass  reproduce_jager_2018_tpehgdb.ipynb  (595 s, reused)
reused the executed copies of 2026-12-03 04:14 UTC: nothing the run reads has changed since (hash e17c3bd6f8e5). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/jager-2018/handover
jager-2018.yaml
reproduce_jager_2018.ipynb
reproduce_jager_2018_tpehgdb.ipynb
tpehgt.py
```

**Agent calls Bash**

```bash
ls tests | head -30; cd $TMPDIR && . dev/bin/activate && uv pip install -q pytest 2>&1|tail -1; cd  && timeout 600 python -m pytest -q -x tests 2>&1 | tail -15
```

```
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
........................................................................ [ 25%]
........................................................................ [ 51%]
........................................................................ [ 77%]
..................s...........................................           [100%]
277 passed, 1 skipped in 256.48s (0:04:16)
```

**Agent calls Bash**

```bash
grep -n "—\|rather\|\*\*" attempts/jager-2018-01.yaml entries/jager-2018/README.md entries/jager-2018/tpehgt.py | head; python - <<'EOF'
import nbformat,re
for p in ['entries/jager-2018/reproduce_jager_2018.ipynb','entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb']:
    nb=nbformat.read(p,4)
    for c in nb.cells:
        if c.cell_type=='markdown':
            t=c.source
            if '—' in t or 'rather' in t: print(p,'bad',t[:80])
            for m in re.findall(r'\*\*[^*]+\*\*',t):
                if not m.startswith('**Result'): print(p,m)
EOF
git status --short | head; date -u
```

```
entries/jager-2018/tpehgt.py:91:    with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
entries/jager-2018/tpehgt.py:184:    L = n if nfft == "n" else int(2 ** np.ceil(np.log2(n)))
entries/jager-2018/tpehgt.py:186:    P = np.abs(X) ** 2
entries/jager-2018/tpehgt.py:274:    return float((m1 - m2) ** 2 / (4 * (v1 + v2)) + 0.5 * np.log((v1 + v2) / (2 * np.sqrt(v1 * v2))))
entries/jager-2018/tpehgt.py:449:    with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
entries/jager-2018/tpehgt.py:470:        with fsspec.open(DB_URL + f"tpehgdb/{name}.{ext}", "rb", block_size=2**20) as f:
entries/jager-2018/tpehgt.py:507:            Xb, yb = balance(X[~te], y[~te], int(rng.integers(2**31)))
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
Thu Dec  3 04:21:25 UTC 2026
```

**Agent calls Bash**

```bash
git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|profile\|ripgrep\|vscode\|zprofile\|zshrc\)"; ls -la .bashrc .idea 2>&1 | head -3
```

```
?? attempts/jager-2018-01.yaml
?? entries/jager-2018/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 02:03 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 02:03 .idea
```

**Agent calls Bash**

```bash
ls -la scripts | head; ls entries/jager-2018 executed/jager-2018 | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 02:03 scripts
entries/jager-2018:
README.md
__pycache__
entry.yaml
reproduce_jager_2018.ipynb
reproduce_jager_2018_tpehgdb.ipynb
requirements.in
requirements.lock.txt
tpehgt.py

executed/jager-2018:
handover
reproduce_jager_2018.ipynb
reproduce_jager_2018_tpehgdb.ipynb
result.json
```

**Agent calls Bash**

```bash
rm -rf entries/jager-2018/__pycache__ && python tools/entry.py all entries/jager-2018 2>&1 | grep -v "WARNING\|TCP" | tail -3; date -u
```

```
pass  reproduce_jager_2018.ipynb  (950 s, reused)
pass  reproduce_jager_2018_tpehgdb.ipynb  (595 s, reused)
reused the executed copies of 2026-12-03 04:14 UTC: nothing the run reads has changed since (hash e17c3bd6f8e5). Nothing was executed and no environment was built; --fresh runs it again.
Thu Dec  3 04:21:40 UTC 2026
```

**Agent**

I've done steps 1 to 6 of the Author section and built the handover. Both notebooks pass `entry.py all` (15.8 and 9.9 min) and `check` reports 0 errors. Nothing is committed.

**1. Outcomes** (26 claims, none blocked)

| Claim | Outcome |
|---|---|
| tpehgt-composition | partially reproduced (non-pregnant interval mean 102.2 s, paper says 92 s) |
| labor-split-counts | reproduced (the "at most 3 weeks" reading) |
| fig5-6-example-spectrograms | reproduced |
| fig7-b1-peak-frequency | not reproduced |
| harmonics-b2-b3 | reproduced (44 of 84 intervals, just over half) |
| table1-contraction-pa-b1 | not reproduced |
| table1-dummy-pa-b1 | not reproduced |
| table1-ratio-toco-s2 | not reproduced |
| fig13-dummy-above-contraction | partially reproduced |
| fig13-s1-strongest-dummy | reproduced |
| term-above-preterm-pa-b1 | partially reproduced (seed sensitive) |
| fig13-term-labor-drop | reproduced |
| fig15-nonpregnant-like-preterm | partially reproduced |
| fig15-dummy-more-separable | partially reproduced |
| fig16-se-b1-toco | not reproduced (assumed) |
| table2-pa-top-ranked | reproduced |
| table3-pa-b1-classification | not reproduced |
| table4-s2-se-b2-most-selected | not reproduced (assumed, seed sensitive) |
| table5ab-preterm-term-classification | not reproduced |
| table5cd-labor-nonlabor-classification | not reproduced |
| table6-nonpregnant-one-toco-feature | not reproduced |
| table7-nonpregnant-classification | reproduced (assumed) |
| tpehgdb-pa-top-ranked | not reproduced (assumed) |
| tpehgdb-se-most-selected | not reproduced (assumed, seed sensitive) |
| tpehgdb-table10-classification | reproduced (assumed) |
| tpehgdb-outperforms | not reproduced (assumed) |

**2. Dataset, assumptions and questions**
- **Version and checks:** tpehgt 1.0.0 is the only version and the one the claims file names. All 95 files match SHA256SUMS. Counts, weeks and the 20 Hz sampling agree with the paper. The stored filtered channels match an order-4 zero-phase Butterworth band-pass. The annotations share the TOCO clock, and no record is deposited twice.
- **Finding 1 (minor):** the interval positions of the five non-pregnant records are copied from five term records (n001 from t002, and so on). Neither the files nor the paper say so.
- **Finding 2 (minor):** the mean length of the non-pregnant dummy intervals is 102.2 s in the files and 92 s in the paper.
- **Main assumption, the sample-entropy tolerance (O1):**
  - I took r = 0.15 in the stored digital units. That is the paper's literal wording, and with it the paper's own Table 6 feature subsets give its Table 7 accuracies (99.06% where 99.06% is printed).
  - With r = 0.15 times the SD, the same subsets give 43.5 to 92.9%. With r = 0.15 mV, every value is 0.
  - Under the digital reading, the separation of non-pregnant from pregnant records comes from the stored gain: 13107 per mV against 819 per mV. The band-limited amplitudes are of the same order in both groups.
  - Both readings are shown for every claim that uses sample entropy.
- **Questions for the paper's authors** (filed as findings in the record):
  - Which units does r refer to?
  - Was balancing done before cross-validation? With ADASYN inside the training folds only, no early TPEHG DB preterm record is recognised (Se 0%; preterm covariance rank 18 of 22).
  - What FFT length, smoothing and Bhattacharyya formula did you use? Table 1 matches in 3 to 8 of 16 cells, and Table 2's criterion values are 2.5 to 8.2 times smaller than ours.
- **Questions to a reader:** none.
- **Outside data:** the TPEHG DB claims are tested on PhysioNet tpehgdb 1.0.1, listed under `inputs`. There, r = 0.15 SD would take an estimated 5.3 h, so it was not run.

**3. Where the protocol was unclear**
1. It doesn't say whether agreement with the paper's own printed results counts as support for a reading. I counted it, together with the literal wording, and stated it in the record.
2. For `data: elsewhere` claims tested on another PhysioNet project, it doesn't say whether that project belongs in the entry's `related`. I listed tpehgdb as `uses_data` and under `inputs`, not under `datasets`.
3. It asks for the SHA-256 of every file read in the notebook header, which is impractical for the 600 outside files. I give their SHA256SUMS hash and check each file in code.
4. Some claims reuse another claim's random feature selection (Tables 5 and 7 use the selections of Tables 4 and 6). I paired the seed offsets.
5. It's unclear whether `assumed` applies when every reading gives the same outcome. I set it only where the outcome differs between readings, or where the other reading could not run.
6. There is no rule for undefined sample entropies. I used the largest finite value as a standard choice.
7. There is no finding kind for a paper-side evaluation leak (balancing before cross-validation). I used `other`, about the paper.
8. Problems in an outside dataset have no place in the record, for example one tpehgdb record that is 12.6 min long. I left them out.

**4. Runtime and failures**
The run took about 2 h 20 min (02:04 to 04:22 UTC). The notebooks take 15.8 and 9.9 min. The repository tests pass (277 passed, 1 skipped). Nothing failed at the end. The earlier errors during development (missing values in SMOTE, a key error) were fixed.

Files are in `entries/jager-2018/`:
- reproduce_jager_2018.ipynb
- reproduce_jager_2018_tpehgdb.ipynb
- tpehgt.py
- README.md
- entry.yaml

The attempt record is `attempts/jager-2018-01.yaml`, and the handover is in `executed/jager-2018/handover/`.

## End of run

104 turns, 135 minutes, $10.83 at API prices, result: success.
