# frassineti-2024 · recorder · run 52185466004

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; head -n 3 docs/pilot-notes/knierim-2000-02.md; echo; python tools/readme_row.py frassineti-2024; ls -la transcripts/frassineti-2024 summaries | head -40; wc attempts/frassineti-2024-01.yaml claims/frassineti-2024.yaml
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/b1aoexqtn.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/frassineti-2024-01.yaml; grep -n -A40 'siena-scalp-eeg' targets/dandisets.json | head -80
```

```
<persisted-output>
Output too large (103.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bi9rvrn72.txt

Preview (first 2KB):
schema_version: 3
id: frassineti-2024-01
datasets:
- archive: physionet
  id: siena-scalp-eeg
  version: 1.0.0
  doi: 10.13026/5d4a-j060
  relation: primary
paper: doi:10.1162/netn_a_00367
date: '2026-12-27'
entry: frassineti-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/frassineti-2024.yaml
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bmnk2ez20.txt

Preview (first 2KB):
# Claims for Frassineti, Catrambone, Lanata & Valenza (2024), Network Neuroscience volume 8(2), from page 541,
# on PhysioNet siena-scalp-eeg.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# Text read: the version of record as served by PubMed Central (PMC11168720, JATS flattened), main
# text and Methods, and the supplement PDF (netn-8-2-541-s001, Figures S1 to S4). The main PDF was
# not supplied; the images of Figures 1 to 3 were read from the Europe PMC package of the article.
#
# Data the paper used: the Siena Scalp EEG Database, 14 subjects (9 male, 5 female, 20 to 71 years),
# simultaneous EEG and ECG at 512 Hz, 128 hours in all, 47 seizures labelled by clinicians with
# onset and offset; focal left temporal (9 subjects), focal right temporal (4) and focal to
# bilateral tonic-clonic (1). 29 EEG channels: Fp1, F3, C3, P3, O1, F7, T3, T5, Fc1, Fc5, Cp1, Cp5,
# F9, Fz, Cz, Pz, Fp2, F4, C4, P4, O2, F8, T4, T6, Fc2, Fc6, Cp2, Cp6, F10. Subject PN10 lacks Fc1,
# Fc5, Cp1, Cp5, F9, Fc2, Fc6, Cp2, Cp6 and F10 (19 channels used). PN12 was excluded for too little
# preictal and postictal data, leaving 38 seizures from 13 subjects. The paper does not list them.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/frassineti-2024 && for f in *report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bepqva7w2.txt

Preview (first 2KB):
=== author-report.md
The attempt on frassineti-2024 is finished and handed over for verification. Of the 26 claims, 8 are reproduced, 4 partially reproduced and 14 not reproduced. None is blocked, and 18 rest on an assumption. The clean run passes and `entry.py check` gives 0 errors. Nothing is committed, and I did not verify my own work.

**Main result.** The paper reports a wide drop after seizures in the heart-to-brain direction, from LF power. That does not appear under any reading named in the claims file.
- **2019 model (adopted):** the brain-to-HF direction is higher before seizures, at 24 to 29 of 29 channels in all four EEG bands.
- **2025 model:** brain-to-LF is higher after seizures instead.
- **Less smoothing of the HRV power (20 s or less, where MATLAB's default gives 60 s):** a few LF-to-brain channels move in the paper's direction, at most 12 of 29 for any band.

## 1. Outcomes

| Claim | Outcome | Assumed |
|---|---|---|
| fig1-htb-lf-widespread | not reproduced | yes |
| fig1-htb-lf-theta-almost-all | not reproduced | no |
| fig1-htb-lf-beta-regions | not reproduced | yes |
| fig1-htb-lf-minimum-p | not reproduced | no |
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/b1aoexqtn.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 528 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bepqva7w2.txt"
}
```

```
1	=== author-report.md
2	The attempt on frassineti-2024 is finished and handed over for verification. Of the 26 claims, 8 are reproduced, 4 partially reproduced and 14 not reproduced. None is blocked, and 18 rest on an assumption. The clean run passes and `entry.py check` gives 0 errors. Nothing is committed, and I did not verify my own work.
3	
4	**Main result.** The paper reports a wide drop after seizures in the heart-to-brain direction, from LF power. That does not appear under any reading named in the claims file.
5	- **2019 model (adopted):** the brain-to-HF direction is higher before seizures, at 24 to 29 of 29 channels in all four EEG bands.
6	- **2025 model:** brain-to-LF is higher after seizures instead.
7	- **Less smoothing of the HRV power (20 s or less, where MATLAB's default gives 60 s):** a few LF-to-brain channels move in the paper's direction, at most 12 of 29 for any band.
8	
9	## 1. Outcomes
10	
11	| Claim | Outcome | Assumed |
12	|---|---|---|
13	| fig1-htb-lf-widespread | not reproduced | yes |
14	| fig1-htb-lf-theta-almost-all | not reproduced | no |
15	| fig1-htb-lf-beta-regions | not reproduced | yes |
16	| fig1-htb-lf-minimum-p | not reproduced | no |
17	| fig1-htb-hf-less-spread | not reproduced | yes |
18	| fig1-htb-hf-theta-right-posterior | not reproduced | no |
19	| fig1-htb-hf-alpha-frontal | not reproduced | no |
20	| fig1-htb-hf-delta-small-cluster | not reproduced | no |
[... 368 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bmnk2ez20.txt"
}
```

```
1	# Claims for Frassineti, Catrambone, Lanata & Valenza (2024), Network Neuroscience volume 8(2), from page 541,
2	# on PhysioNet siena-scalp-eeg.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC11168720, JATS flattened), main
7	# text and Methods, and the supplement PDF (netn-8-2-541-s001, Figures S1 to S4). The main PDF was
8	# not supplied; the images of Figures 1 to 3 were read from the Europe PMC package of the article.
9	#
10	# Data the paper used: the Siena Scalp EEG Database, 14 subjects (9 male, 5 female, 20 to 71 years),
11	# simultaneous EEG and ECG at 512 Hz, 128 hours in all, 47 seizures labelled by clinicians with
12	# onset and offset; focal left temporal (9 subjects), focal right temporal (4) and focal to
13	# bilateral tonic-clonic (1). 29 EEG channels: Fp1, F3, C3, P3, O1, F7, T3, T5, Fc1, Fc5, Cp1, Cp5,
14	# F9, Fz, Cz, Pz, Fp2, F4, C4, P4, O2, F8, T4, T6, Fc2, Fc6, Cp2, Cp6, F10. Subject PN10 lacks Fc1,
15	# Fc5, Cp1, Cp5, F9, Fc2, Fc6, Cp2, Cp6 and F10 (19 channels used). PN12 was excluded for too little
16	# preictal and postictal data, leaving 38 seizures from 13 subjects. The paper does not list them.
17	#
18	# Code: the paper links github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices, which returned
19	# 404 on 2026-12-27. The same author's Brain-Heart-Interaction-Indexes describes itself as the 2019
20	# model the paper cites, and was read in its place, at two commits.
[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a42ae8c-9894-45f4-8221-acd93729136e/tool-results/bi9rvrn72.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: frassineti-2024-01
3	datasets:
4	- archive: physionet
5	  id: siena-scalp-eeg
6	  version: 1.0.0
7	  doi: 10.13026/5d4a-j060
8	  relation: primary
9	paper: doi:10.1162/netn_a_00367
10	date: '2026-12-27'
11	entry: frassineti-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1414 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'siena-scalp-eeg' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
if isinstance(d,dict):
    for k in d:
        if 'siena' in k: print(k,json.dumps(d[k],indent=1)[:5000])
E
cat summaries/README.md; for f in abramson-2023 adams-2017 alasfour-2024; do cat summaries/$f-01.md; echo; done; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decod
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'siena' targets/dandisets.json | cut -c1-300; ls targets; grep -rli siena targets | head; grep -n -i 'dandisets.json\|catalystneuro' docs/agents/recorder.md | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d), list(d)[:3] if isinstance(d,dict) else json.dumps(d[0])[:600])"
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/physionet.json
3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
5:   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
<class 'dict'> 5 ['schema_version', 'generated', 'source']
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/physionet.json'))
print({k:(v if not isinstance(v,(list,dict)) else len(v)) for k,v in d.items()})
def w(x):
    if isinstance(x,dict):
        if 'siena-scalp-eeg' in [v for v in x.values() if isinstance(v,str)]: print(json.dumps(x,indent=1)[:4000]); return
        for k,v in x.items():
            if k=='siena-scalp-eeg': print(json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
grep -c catalystneuro targets/physionet.json; for f in stenner-2023 adams-2017; do ls docs/pilot-notes | grep $f; done
```

```
{'schema_version': 1, 'archive': 'physionet', 'generated': '2026-12-27T16:06:46+00:00', 'source': "https://physionet.org/api/v1/project/published/ and each version's SHA256SUMS.txt, chosen by hand (tools/build_physionet_targets.py)", 'note': 'Open-access PhysioNet projects chosen by hand to test the pipeline on PhysioNet: thirty-four datasets from many fields, each with the open-access research paper that reports findings from its data. 9 more were added on 2026-12-27, chosen for neuroscience and the physiology of sleep, ageing and movement.', 'counts': 1, 'targets': 43}
{
 "id": "siena-scalp-eeg",
 "name": "Siena Scalp EEG Database",
 "url": "https://physionet.org/content/siena-scalp-eeg/1.0.0/",
 "doi": "10.13026/5d4a-j060",
 "published_version": "1.0.0",
 "core_doi": "10.13026/s309-a395",
 "versions": [
  "1.0.0"
 ],
 "version_dois": [
  "10.13026/s309-a395",
  "10.13026/5d4a-j060"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2020-08-11",
 "license": "Creative Commons Attribution 4.0 International Public License",
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/physionet.json'))
t=[x for x in d['targets'] if x['id']=='siena-scalp-eeg'][0]
print(repr(t.get('catalystneuro')), [k for k in t])
E
cat > docs/pilot-notes/frassineti-2024-01.md <<'E'
# frassineti-2024, Frassineti et al. 2024

Eight claims reproduced on the dataset, four partially and 14 not reproduced;
none is blocked. 19 outcomes rest on an assumption, most of them that the 2019
version of the authors' model is adopted where readings disagree, or that heart
rate variability (HRV) power is smoothed over 60 s, MATLAB's default for a
10-min window. Both verification rounds agreed with all 26 outcomes and nothing
was proposed after the second, so there was no third round. It pins version
1.0.0. The paper, Frassineti, Catrambone, Lanata and Valenza (Network
Neuroscience 8(2), doi:10.1162/netn_a_00367), estimates the directional
interplay between EEG bands and the low-frequency (LF) and high-frequency (HF)
power of HRV in the 10 min before and after 38 focal seizures of 13 subjects,
and reports that it is lower after seizures, most widely from heart to brain
and from LF power. The claims were written from the version of record, the
supplement and the images of Figures 1 to 3. The code address in the paper
returns 404, so the model was ported from the same author's similarly named
repository, at a commit of 2019 (reading A) and one of 2025 (reading B). Every
claim could be tested, but on 40 seizures of the 13 subjects, as the paper does
not list its 38. No channel is significant for LF to delta, theta or alpha
under any named reading, where the paper has most of the 29. In reading A the
difference lies in the other direction, with brain-to-HF higher before seizures
at 29 channels for delta and theta, 25 for alpha and 24 for beta, and
heart-to-brain has 0 significant channels against 107 for brain-to-heart. With
the 2025 code brain-to-LF is higher after seizures instead, beta to LF at all 29
channels. `fig1-postictal-lower` therefore reproduces on the brain-to-HF pairs
alone and for the 2019 code only, as does `fig1-bth-lf-none`, and
`fig1-bth-hf-central` is partial because the effect covers the whole scalp.
Theta to HF is higher in every preictal minute than in every postictal one under
both models. `fig1-right-lateralization` reproduces by a small margin (51
against 45 channels) that the paper does not test, and `fig3-hf-theta-recovery`
is weak evidence, as there is no drop to recover from. Far from seizures, the
surrogate comparison finds nothing, and the window 1 h before the first seizure
differs from the postictal one in four pairs and from the preictal one in none,
though only two of the four are among the paper's six. The way power is computed
matters too: with 2 s EEG band power and HRV power smoothed over 30 s or less,
some LF-to-brain channels are higher before seizures, at most 16 of 29 for a
pair, and with power computed on the whole recording and then cut, three more
Figure 3 claims and `fig1-bth-hf-central` would reproduce in full, but that
smoothing reaches across the seizure and mixes the two periods. Round 1 found
that the smoothing window decides several outcomes, that the two models often
give opposite answers, that the brain-to-HF effect might reflect EEG amplitude,
that the port dropped the first brain-to-heart value and that its lag window
might be half the intended length; in reply the slip and the window were
corrected, variants were added, and the effect was found to stay at all 29
channels with the EEG level removed, with no outcome changed. Round 2 found
sentences the outputs did not support, among them that the right-hemisphere
margin comes from EEG amplitude, which rested on a ceiling effect, and they were
corrected. The author asked a reader no questions. The author's session ran from
19:05 to 20:09 UTC, and the notebook ran in 308 s at first; the full re-runs
took 12 minutes after round 1 and about 10 minutes after round 2. No clean run
failed, but MATLAB could not be run, so its exact behaviour is unconfirmed, and
the author displayed the entry metadata of another paper while checking an id
format, from which nothing was used.

The seizure list of PN14 gives the start of recording PN14-3 as 16.17.45, where
the EDF header has 19:17:45, which fits the listed end; with the listed start
the seizure would be sought 3 h too late in the file, at 17540 s in place of
6740 s (major). The other findings on the data are minor. The list of PN00 gives
the end of seizure 3 as 19.29.29, 61 min after its start and after the end of
the recording, and it was read as 18.29.29. In the six PN10 recordings ten
channels labelled as EEG carry one common signal (median correlation 0.95 to
1.00, against 0.04 to 0.23 among the other 19); the seizure list leaves them
out, but nothing in the EDF files marks them. 19 of 41 recordings are 20 s
longer than the listed times and the start of PN05-3 differs by 10 s, so seizure
times there may be off by up to 20 s; some listed file names are not those of
the files, and PN10 seizure 2 has two end times. Two EEG channels are flat in
PN09-2 (T3 and O1) and in PN09-3 (T3 and Pz), which the documentation does not
say. The ECG of PN03-1 gives no readable heartbeats in the 10 min after its
seizure. `subject_info.csv` lists 8 men and 6 women where the project page and
the paper give 9 and 5, and its recorded times sum to 128.4 h where the files
hold 141.0 h. All 41 EDF headers state a 50 Hz notch filter that the stored
signals do not show, and the ECG channels the lists call EKG 1 and EKG 2 are
labelled only 1 and 2. In the authors' 2019 code, the usage example assigns the
brain-to-LF and brain-to-HF outputs the wrong way round, and in the paper the
Results say that LF to delta decreases in Figure 3 where the Discussion speaks
of a constant increase. The questions put to the paper's authors are which
version of the model, power settings and value per window were used, and which
output each row of Figure 1 shows, as the brain-to-HF maps found here resemble
the paper's heart-to-brain LF maps in extent and smallest p value, which the
record calls an observation and not evidence of an error; how the cluster
correction was made; how shorter windows, the z-score of Figure 3 and the window
1 h before the first seizure were defined and the 28 and 25 events counted;
which three of the 41 eligible seizures were left out and why; and which maps
the sentences on the right hemisphere and the main functional direction
describe.

The author's points on the protocol: the claims file calls the Wigner-Ville
smoothing a standard choice though it can change outcomes, and the default was
kept with shorter windows run as variants; it does not say whether variants
beyond the named readings count when judging that the readings agree, and an
outcome that a smoothing variant changed was marked as assumed; it is unclear
whether `assumed` applies when the criterion names the reading to adopt, and it
was set; nor is it clear whether `seed_sensitive` applies when only a reading
that was not adopted depends on the seed, and it was left off; there is no rule
for excluding a unit with unusable signals, and a seizure was dropped when more
than half the beats in a window were artifacts, with the result shown with it
included; EDF files read by byte range cannot be checksummed, so only the 16
small files were checked; the wfdb instruction does not fit a dataset of EDF
recordings, and a small range reader was written; and it is unclear how to rate
a problem that the documentation covers but the files do not mark, as with the
PN10 channels, which was rated minor.
E
cat > summaries/frassineti-2024-01.md <<'E'
The paper's central finding, that the influence of low-frequency heart rate variability on the EEG drops across most of the scalp after focal seizures, did not hold up in this data. Brain-heart interplay was lower after seizures, as reported, but only in the brain-to-heart direction toward high-frequency variability, and only with the 2019 version of the authors' model. The most likely reason is that the paper does not say which model version or signal power settings it used, and its code link is dead. The minute-by-minute drop in theta-to-heart interplay did reproduce under both model versions. The predominance of the right hemisphere held by a small margin, and the control comparisons far from seizures also reproduced.
E
wc -w summaries/frassineti-2024-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/frassineti-2024-01.md summaries/frassineti-2024-01.md; git status --short docs summaries
```

```
[] ['id', 'name', 'url', 'doi', 'published_version', 'core_doi', 'versions', 'version_dois', 'resource_type', 'access_policy', 'dua', 'published', 'license', 'description', 'asset_count', 'size_gb', 'data_standards', 'checksums', 'files', 'readme', 'code', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro']
116 summaries/frassineti-2024-01.md
?? docs/pilot-notes/frassineti-2024-01.md
?? summaries/frassineti-2024-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/frassineti-2024-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""alone and for the 2019 code only, as does `fig1-bth-lf-none`, and
`fig1-bth-hf-central` is partial because the effect covers the whole scalp.
""","""alone and for the 2019 code only, `fig1-bth-lf-none` also holds for that code
only, and `fig1-bth-hf-central` is partial because the effect covers the whole
scalp.
""")
r("""Figure 3 claims and `fig1-bth-hf-central` would reproduce in full, but that
smoothing reaches across the seizure and mixes the two periods.""","""Figure 3 claims and `fig1-bth-hf-central` would reproduce in full and
`fig3-hf-theta-recovery` would be lost, but that smoothing reaches across the
seizure and mixes the two periods.""")
r("the notebook ran in 308 s at first;","the notebook ran in 308 s at its end;")
open(p,'w').write(s)
E
cat docs/pilot-notes/frassineti-2024-01.md
```

```
# frassineti-2024, Frassineti et al. 2024

Eight claims reproduced on the dataset, four partially and 14 not reproduced;
none is blocked. 19 outcomes rest on an assumption, most of them that the 2019
version of the authors' model is adopted where readings disagree, or that heart
rate variability (HRV) power is smoothed over 60 s, MATLAB's default for a
10-min window. Both verification rounds agreed with all 26 outcomes and nothing
was proposed after the second, so there was no third round. It pins version
1.0.0. The paper, Frassineti, Catrambone, Lanata and Valenza (Network
Neuroscience 8(2), doi:10.1162/netn_a_00367), estimates the directional
interplay between EEG bands and the low-frequency (LF) and high-frequency (HF)
power of HRV in the 10 min before and after 38 focal seizures of 13 subjects,
and reports that it is lower after seizures, most widely from heart to brain
and from LF power. The claims were written from the version of record, the
supplement and the images of Figures 1 to 3. The code address in the paper
returns 404, so the model was ported from the same author's similarly named
repository, at a commit of 2019 (reading A) and one of 2025 (reading B). Every
claim could be tested, but on 40 seizures of the 13 subjects, as the paper does
not list its 38. No channel is significant for LF to delta, theta or alpha
under any named reading, where the paper has most of the 29. In reading A the
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/frassineti-2024-01.md'
s=open(p).read().strip().split('\n\n')
s=[s[0]]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in s[1:]]
open(p,'w').write('\n\n'.join(s)+'\n')
E
wc docs/pilot-notes/frassineti-2024-01.md; git status --short docs summaries attempts entries claims
```

```
102 1321 7486 docs/pilot-notes/frassineti-2024-01.md
?? docs/pilot-notes/frassineti-2024-01.md
?? summaries/frassineti-2024-01.md
```

**Agent**

I wrote the notes and the summary and changed no other file. `targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/physionet.json` instead, where the `catalystneuro` field is empty, so the notes have no CatalystNeuro sentence. The paper's title is not in the sources, so the notes give only authors, journal and DOI.

**`docs/pilot-notes/frassineti-2024-01.md`**

# frassineti-2024, Frassineti et al. 2024

Eight claims reproduced on the dataset, four partially and 14 not reproduced; none is blocked. 19 outcomes rest on an assumption, most of them that the 2019 version of the authors' model is adopted where readings disagree, or that heart rate variability (HRV) power is smoothed over 60 s, MATLAB's default for a 10-min window. Both verification rounds agreed with all 26 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Frassineti, Catrambone, Lanata and Valenza (Network Neuroscience 8(2), doi:10.1162/netn_a_00367), estimates the directional interplay between EEG bands and the low-frequency (LF) and high-frequency (HF) power of HRV in the 10 min before and after 38 focal seizures of 13 subjects, and reports that it is lower after seizures, most widely from heart to brain and from LF power. The claims were written from the version of record, the supplement and the images of Figures 1 to 3. The code address in the paper returns 404, so the model was ported from the same author's similarly named repository, at a commit of 2019 (reading A) and one of 2025 (reading B). Every claim could be tested, but on 40 seizures of the 13 subjects, as the paper does not list its 38. No channel is significant for LF to delta, theta or alpha under any named reading, where the paper has most of the 29. In reading A the difference lies in the other direction, with brain-to-HF higher before seizures at 29 channels for delta and theta, 25 for alpha and 24 for beta, and heart-to-brain has 0 significant channels against 107 for brain-to-heart. With the 2025 code brain-to-LF is higher after seizures instead, beta to LF at all 29 channels. `fig1-postictal-lower` therefore reproduces on the brain-to-HF pairs alone and for the 2019 code only, `fig1-bth-lf-none` also holds for that code only, and `fig1-bth-hf-central` is partial because the effect covers the whole scalp. Theta to HF is higher in every preictal minute than in every postictal one under both models. `fig1-right-lateralization` reproduces by a small margin (51 against 45 channels) that the paper does not test, and `fig3-hf-theta-recovery` is weak evidence, as there is no drop to recover from. Far from seizures, the surrogate comparison finds nothing, and the window 1 h before the first seizure differs from the postictal one in four pairs and from the preictal one in none, though only two of the four are among the paper's six. The way power is computed matters too: with 2 s EEG band power and HRV power smoothed over 30 s or less, some LF-to-brain channels are higher before seizures, at most 16 of 29 for a pair, and with power computed on the whole recording and then cut, three more Figure 3 claims and `fig1-bth-hf-central` would reproduce in full and `fig3-hf-theta-recovery` would be lost, but that smoothing reaches across the seizure and mixes the two periods. Round 1 found that the smoothing window decides several outcomes, that the two models often give opposite answers, that the brain-to-HF effect might reflect EEG amplitude, that the port dropped the first brain-to-heart value and that its lag window might be half the intended length; in reply the slip and the window were corrected, variants were added, and the effect was found to stay at all 29 channels with the EEG level removed, with no outcome changed. Round 2 found sentences the outputs did not support, among them that the right-hemisphere margin comes from EEG amplitude, which rested on a ceiling effect, and they were corrected. The author asked a reader no questions. The author's session ran from 19:05 to 20:09 UTC, and the notebook ran in 308 s at its end; the full re-runs took 12 minutes after round 1 and about 10 minutes after round 2. No clean run failed, but MATLAB could not be run, so its exact behaviour is unconfirmed, and the author displayed the entry metadata of another paper while checking an id format, from which nothing was used.

The seizure list of PN14 gives the start of recording PN14-3 as 16.17.45, where the EDF header has 19:17:45, which fits the listed end; with the listed start the seizure would be sought 3 h too late in the file, at 17540 s in place of 6740 s (major). The other findings on the data are minor. The list of PN00 gives the end of seizure 3 as 19.29.29, 61 min after its start and after the end of the recording, and it was read as 18.29.29. In the six PN10 recordings ten channels labelled as EEG carry one common signal (median correlation 0.95 to 1.00, against 0.04 to 0.23 among the other 19); the seizure list leaves them out, but nothing in the EDF files marks them. 19 of 41 recordings are 20 s longer than the listed times and the start of PN05-3 differs by 10 s, so seizure times there may be off by up to 20 s; some listed file names are not those of the files, and PN10 seizure 2 has two end times. Two EEG channels are flat in PN09-2 (T3 and O1) and in PN09-3 (T3 and Pz), which the documentation does not say. The ECG of PN03-1 gives no readable heartbeats in the 10 min after its seizure. `subject_info.csv` lists 8 men and 6 women where the project page and the paper give 9 and 5, and its recorded times sum to 128.4 h where the files hold 141.0 h. All 41 EDF headers state a 50 Hz notch filter that the stored signals do not show, and the ECG channels the lists call EKG 1 and EKG 2 are labelled only 1 and 2. In the authors' 2019 code, the usage example assigns the brain-to-LF and brain-to-HF outputs the wrong way round, and in the paper the Results say that LF to delta decreases in Figure 3 where the Discussion speaks of a constant increase. The questions put to the paper's authors are which version of the model, power settings and value per window were used, and which output each row of Figure 1 shows, as the brain-to-HF maps found here resemble the paper's heart-to-brain LF maps in extent and smallest p value, which the record calls an observation and not evidence of an error; how the cluster correction was made; how shorter windows, the z-score of Figure 3 and the window 1 h before the first seizure were defined and the 28 and 25 events counted; which three of the 41 eligible seizures were left out and why; and which maps the sentences on the right hemisphere and the main functional direction describe.

The author's points on the protocol: the claims file calls the Wigner-Ville smoothing a standard choice though it can change outcomes, and the default was kept with shorter windows run as variants; it does not say whether variants beyond the named readings count when judging that the readings agree, and an outcome that a smoothing variant changed was marked as assumed; it is unclear whether `assumed` applies when the criterion names the reading to adopt, and it was set; nor is it clear whether `seed_sensitive` applies when only a reading that was not adopted depends on the seed, and it was left off; there is no rule for excluding a unit with unusable signals, and a seizure was dropped when more than half the beats in a window were artifacts, with the result shown with it included; EDF files read by byte range cannot be checksummed, so only the 16 small files were checked; the wfdb instruction does not fit a dataset of EDF recordings, and a small range reader was written; and it is unclear how to rate a problem that the documentation covers but the files do not mark, as with the PN10 channels, which was rated minor.

**`summaries/frassineti-2024-01.md`**

The paper's central finding, that the influence of low-frequency heart rate variability on the EEG drops across most of the scalp after focal seizures, did not hold up in this data. Brain-heart interplay was lower after seizures, as reported, but only in the brain-to-heart direction toward high-frequency variability, and only with the 2019 version of the authors' model. The most likely reason is that the paper does not say which model version or signal power settings it used, and its code link is dead. The minute-by-minute drop in theta-to-heart interplay did reproduce under both model versions. The predominance of the right hemisphere held by a small margin, and the control comparisons far from seizures also reproduced.

## End of run

15 turns, 1 minutes, $1.25 at API prices, result: success.
