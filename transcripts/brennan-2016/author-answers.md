# brennan-2016 · author-answers · run 52902967365

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; cat questions/brennan-2016.yaml; git ls-files entries/brennan-2016 paper | head -50; ls -la entries/brennan-2016 paper
```

**Agent calls Bash**

```bash
ls claims* papers 2>/dev/null | head; cat $(git ls-files | grep -i 'brennan-2016' | grep -i claims)
```

```
<persisted-output>
Output too large (56KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/b1f8jtt44.txt

Preview (first 2KB):
Thu Dec 31 04:55:23 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
[... 45 more lines not kept]
```

```
<persisted-output>
Output too large (114KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/bgvk00pxd.txt

Preview (first 2KB):
claims:
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
aerts-2018.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
alasfour-2024.yaml
# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
# correlates with temporal activity during naturalistic comprehension", Brain and Language.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
#
[... 22 more lines not kept]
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
cat questions/brennan-2016.yaml; git ls-files | grep -i brennan-2016; ls -la entries/brennan-2016 paper; git log --stat -1 | head -40
```

**Agent calls Read**

```json
{
 "file_path": "claims/brennan-2016.yaml"
}
```

```
1	# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
2	# correlates with temporal activity during naturalistic comprehension", Brain and Language.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
8	# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
9	# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
10	#
11	# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
12	# but not supplied. The main text states every finding claimed here and its corrected p-value
13	# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
14	# S2), the coordinates of each participant's regions (Table S1), the comparison with the
15	# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
16	# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
17	# say how the reversed order or the sensitivity analysis came out, so there is no claim on either.
18	#
19	# CODE. The paper links no analysis code and names no deposit of its data or predictors.
20	#
[... 676 more lines not kept]
```

```
paper: doi:10.1016/j.bandl.2016.04.008
questions:
- claim: predictor-correlations
  asked: '2026-12-31'
  question: The criterion of fig4-cfg-surprisal-all-rois, which this claim uses for its predictors, says
    'Only the syntactic predictors are orthogonalised'. The paper says that all syntactic predictors were;
    it does not say 'only'. Its own r of -0.54 between cfg.surp and word frequency suggests that word
    frequency was too. Should the criterion list, as a second reading, word frequency and prosodic breaks
    also made orthogonal to Word Rate?
  passage: We orthogonalize all syntactic predictors against this baseline, after it has been convolved
    with the HRF (Methods 2.4.2). The cfg.surp model was anti-correlated with unigram frequency (r = −0.54)
    (Methods 2.5).
  why: With frequency orthogonal to Word Rate the correlation is -0.517, within tolerance of -0.54; without
    it, -0.082. The claim stays partially reproduced, as cfg.surp with 3gram.p is 0.384 either way.
  answer: 'Amended. The word ''Only'' said more than the paper does. Methods 2.4.2 says "We
    orthogonalize all syntactic predictors against this baseline" and the Figure 2E legend describes
    the same step, but neither says how word frequency and prosodic breaks were treated. Point (4)
    of fig4-cfg-surprisal-all-rois now gives two readings, (a) these two not orthogonalised, which
    the wording favours, and (b) both made orthogonal to Word Rate. The r of -0.54 bears on (b) but
    does not prove it, since the paper does not say how word frequency was centred or built. This
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/brennan-2016-01.yaml
```

```
<persisted-output>
Output too large (52.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/bshg0kxkj.txt

Preview (first 2KB):
schema_version: 3
id: brennan-2016-01
datasets:
- archive: openneuro
  id: ds002322
  version: 1.0.4
  doi: 10.18112/openneuro.ds002322.v1.0.4
  relation: primary
paper: doi:10.1016/j.bandl.2016.04.008
date: '2026-12-31'
entry: brennan-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/brennan-2016/alice.py"
}
```

```
1	"""Loading and measures for OpenNeuro ds002322 (the Alice fMRI dataset), snapshot 1.0.4.
2	
3	Everything is read from the pinned snapshot into memory; nothing is written to disk.
4	
5	Where the parameters come from ("criterion" is the claims file claims/brennan-2016.yaml, which
6	cites the paper; "paper" is a passage of the paper):
7	
8	- point events at word offsets, canonical HRF, orthogonalised to Word Rate, sampled at 0.5 Hz, first
9	  10 volumes left out: criterion of fig4-cfg-surprisal-all-rois (paper 2.4.1, 2.4.2, Figure 2).
10	- HRF: the SPM8 canonical HRF (two gamma functions, peak 6 s, undershoot 16 s, ratio 6, length
11	  32 s), the standard choice named in the criterion.
12	- high-pass at 1/128 Hz: paper 2.4.1. SPM's discrete cosine filter, as SPM8 is the paper's software.
13	- regions, spheres of 10 mm, t of at least 2.0: criterion of table1-roi-timecourse-counts (2.4.3).
14	- mixed-effects models and likelihood ratio tests: criteria of fig4-cfg-surprisal-all-rois and
15	  table1-latl-markov (paper 2.5).
16	- whole brain model and cluster inference: criterion of fig5-word-rate-localizer (paper 2.6).
17	- movement parameters: re-estimated here from the raw images, with the settings of the deposited SPM
18	  batch files (reference first volume, 5 mm smoothing, 4 mm sampling), as they are not deposited.
19	"""
20	import gzip
[... 919 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/brennan-2016/README.md entries/brennan-2016/entry.yaml entries/brennan-2016/requirements.in; ls -la executed executed/brennan-2016 2>/dev/null|head -30; cat transcripts/brennan-2016/author-report.md; nproc; free -g
```

```
# Brennan et al. (2016) from OpenNeuro ds002322

Tests the findings of [Brennan et al. (2016)](https://doi.org/10.1016/j.bandl.2016.04.008) on
[ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4: fMRI of people
listening to the first chapter of *Alice in Wonderland*, with the authors' word by word values of the
syntactic predictors. 23 participants can be used.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| quiz-scores-above-chance | Reproduced | no |
| table1-roi-timecourse-counts | Partially reproduced | yes |
| predictor-correlations | Partially reproduced | no |
| fig4-cfg-surprisal-all-rois | Partially reproduced | yes |
| fig4-pos-ngrams-four-rois | Partially reproduced | yes |
| fig4-cfg-node-counts-latl-lptl | Partially reproduced | yes |
| fig4-mg-node-counts-four-rois | Partially reproduced | yes |
| table1-latl-markov | Not reproduced | yes |
| table1-latl-cfg | Partially reproduced | yes |
| table1-latl-mg | Reproduced | yes |
| table1-ratl-pos-bigram-cfg-surprisal | Not reproduced | yes |
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (54.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/b54lgzodh.txt

Preview (first 2KB):
##### 0 markdown c00 None
# Reproducing Brennan et al. (2016) from OpenNeuro ds002322

**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.

**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
the damaged file described below has the same checksum in all five snapshots.

**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/b54lgzodh.txt"
}
```

```
1	
2	##### 0 markdown c00 None
3	# Reproducing Brennan et al. (2016) from OpenNeuro ds002322
4	
5	**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
6	structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
7	157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
8	file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
9	supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.
10	
11	**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
12	doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
13	pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
14	the damaged file described below has the same checksum in all five snapshots.
15	
16	**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
17	audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
18	prosodic breaks. It does not hold the movement parameters, the sound power predictor, or the regions.
19	
20	**Outside inputs.** The Harvard-Oxford probabilistic atlas the paper names (copy in
[... 947 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/brennan-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: brennan-2016-01
3	datasets:
4	- archive: openneuro
5	  id: ds002322
6	  version: 1.0.4
7	  doi: 10.18112/openneuro.ds002322.v1.0.4
8	  relation: primary
9	paper: doi:10.1016/j.bandl.2016.04.008
10	date: '2026-12-31'
11	entry: brennan-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 733 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f"\n##### {i} {c.get('id')} {c['metadata'].get('tags')}")
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        print(''.join(t or [])[:9000])
E
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/brk7vhupa.txt

Preview (first 2KB):
##### 1 c01 None
ds002322 1.0.4: 162 files, 26 participants, 23 with preprocessed images

Files read, with their checksums:
  participants.tsv c4e4f87c5ac0a3c51b976fd00c9462f44f506218
  code/annotations.tsv a022d834e833ecf7d0df15132bb6f87348405037
  stimuli/DownTheRabbitHoleFinal_mono_exp120_NR16_pad.wav MD5E-s65590796--36b310929b34ae47f93afa78a714a612.wav
  sub-18/func/sub-18_task-alice_bold.nii.gz MD5E-s104841960--7226fa1eb132a2e83d666c6245c34788.nii.gz
  derivatives/sub-18/sub-18_task-alice_bold_preprocessed.nii.gz MD5E-s287017264--616d013c935871baad653cd84e9302cb.nii.gz
  sub-22/func/sub-22_task-alice_bold.nii.gz MD5E-s108403273--a6fb2de3432f5e1b1681f3f1612a5f9e.nii.gz
  derivatives/sub-22/sub-22_task-alice_bold_preprocessed.nii.gz MD5E-s289024809--af17e82e6ec88ad9be20123a423191a7.nii.gz
  sub-23/func/sub-23_task-alice_bold.nii.gz MD5E-s107552191--3862eb35d6edd96e28737615cdfd5385.nii.gz
  derivatives/sub-23/sub-23_task-alice_bold_preprocessed.nii.gz MD5E-s292746993--21178b079b78d5b9d63ffbb567876743.nii.gz
  sub-24/func/sub-24_task-alice_bold.nii.gz MD5E-s106262355--088c5f19d343d865bfc8fee3264fd48f.nii.gz
  derivatives/sub-24/sub-24_task-alice_bold_preprocessed.nii.gz MD5E-s282860250--1300bb0f597710ff6e4e5d8e0f010c04.nii.gz
  sub-26/func/sub-26_task-alice_bold.nii.gz MD5E-s112419466--b25288a0347e350b48cbab23f8d23cf6.nii.gz
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "orthogonal\|frequency\|baseline\|prosod\|centered\|z-scor\|2\.4\.2" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/brk7vhupa.txt",
 "offset": 50
}
```

```
50	  derivatives/sub-49/sub-49_task-alice_bold_preprocessed.nii.gz MD5E-s279309053--10fa4abe85b2ed46a9e79f70611cc044.nii.gz
51	  sub-50/func/sub-50_task-alice_echo-2_bold.nii.gz MD5E-s58855392--f10276ac1d2f672e65d4cfa87e1dc207.nii.gz
52	  derivatives/sub-50/sub-50_task-alice_bold_preprocessed.nii.gz MD5E-s283259438--3b43036312b55d94130283e4df11ecce.nii.gz
53	  sub-51/func/sub-51_task-alice_echo-2_bold.nii.gz MD5E-s60042914--f1d0bff0ff03a2138cb09f73829b5057.nii.gz
54	  derivatives/sub-51/sub-51_task-alice_bold_preprocessed.nii.gz MD5E-s270677665--3177391f79273eae199e677976e07814.nii.gz
55	  sub-52/func/sub-52_task-alice_echo-2_bold.nii.gz MD5E-s60546927--1be84be774ac3c0169c3b086edb6c064.nii.gz
56	  sub-53/func/sub-53_task-alice_echo-2_bold.nii.gz MD5E-s59357248--f5e8e5bc7db70efef57af4cf8a6c2421.nii.gz
57	  derivatives/sub-53/sub-53_task-alice_bold_preprocessed.nii.gz MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz
58	
59	
60	##### 3 c03 ['sanity', 'finding-participants']
61	                age sex  quiz_score  final_dB   onset  preprocessed  multi_echo
62	participant_id                                                                 
63	18               22   M          11       5.0  0.6570          True       False
64	22               22   M          11      13.0  0.4270          True       False
65	23               19   F          11       5.5  0.2820          True       False
66	24               21   F           7       8.0  0.8020          True       False
67	26               21   M           9       6.0  0.8370          True       False
68	28               18   M          10       7.0  0.6650          True       False
69	30               19   F          10       5.0  0.2910          True       False
[... 801 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; git status --short | head; cat executed/brennan-2016/.clean-run.json executed/brennan-2016/result.json; ls executed/brennan-2016/handover; ls executed/brennan-2016/.venv/bin | head -30; sed -n 1,60p tools/entry.py; grep -n "claims_changed\|answered\|questions" -r tools/*.py | head -20; ls docs/agents; cat docs/agents/author-answers.md 2>/dev/null
```

```
Thu Dec 31 04:55:56 UTC 2026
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
{
 "entry": "brennan-2016",
 "hash": "7403b11d311b8c9569e80857f93ebc8c55981b1ccd4a676dc1f109cd13b31201",
 "finished": 1798690573,
 "results": [
  {
   "notebook": "reproduce_brennan_2016.ipynb",
   "ok": true,
   "seconds": 367,
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brennan-2016 && cat > $TMPDIR/ed.py <<'E'
p='alice.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''- HRF: the SPM8''','''- word frequency and prosodic breaks: point (4) of the same criterion leaves open whether they were made
  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal.
- HRF: the SPM8''')
r('''    """Word frequency and prosodic breaks made orthogonal to Word Rate (variant "orth"; see notebook)."""''',
'''    """Word frequency and prosodic breaks made orthogonal to the convolved Word Rate.

    Reading (b) of point (4) in the criterion of fig4-cfg-surprisal-all-rois; reading (a) leaves them.
    """''')
r('''    "full": the main reading. "nosconv": sound power not convolved. "orth": frequency and breaks
    orthogonal to Word Rate as well. "mid": sampled at the middle of each volume (SPM's default).
    """
    D = predictors(a, power, onset)
    return dict(full=D, nosconv=predictors(a, power, onset, convolve_sound=False), orth=orth_controls(D),
                mid=predictors(a, power, onset, shift=TR / 2))
''','''    "full": the main reading. "nosconv": sound power not convolved. "orth", "orth_nosconv": the same two
    with frequency and breaks orthogonal to Word Rate, reading (b) of point (4). "mid", "orth_mid":
    sampled at the middle of each volume (SPM's default), a variant.
    """
    D, N = predictors(a, power, onset), predictors(a, power, onset, convolve_sound=False)
    M = predictors(a, power, onset, shift=TR / 2)
    return dict(full=D, nosconv=N, orth=orth_controls(D), orth_nosconv=orth_controls(N), mid=M,
                orth_mid=orth_controls(M))
''')
r('''bold="raw", hp=False, sound="conv", corr=True)
MODEL = ("bold", "hp", "sound", "corr")''','''bold="raw", hp=False, sound="conv", corr=True, ctrl="asis")
MODEL = ("bold", "hp", "sound", "corr", "ctrl")
TABLE = {("conv", "asis"): "full", ("raw", "asis"): "nosconv", ("conv", "orth"): "orth",
         ("raw", "orth"): "orth_nosconv"}      # (sound, ctrl) -> table of tables()''')
r('''def select(R, roi, key, sound="conv"):
    """Participants with the region under a reading: list of (sub, centre)."""
    loc = "nosconv" if (sound == "raw" and key["loc"] == "full") else key["loc"]
''','''def select(R, roi, key, sound="conv", ctrl="asis"):
    """Participants with the region under a reading: list of (sub, centre)."""
    loc = TABLE[sound, ctrl] if key["loc"] == "full" else key["loc"]
''')
r('''    ys, Dc, Dr, models = args
    out = []
    for m in models:
        t = roi_tests(ys, Dc if m["sound"] == "conv" else Dr, m["bold"], m["hp"], m["corr"])
''','''    ys, Ds, models = args
    out = []
    for m in models:
        t = roi_tests(ys, Ds, m["bold"], m["hp"], m["corr"])
''')
r('''def grid(R, Dc, Dr, workers=4):
    """roi_tests under every reading of the region and of the model; one row per predictor."""''',
'''def grid(R, sets, workers=4):
    """roi_tests under every reading of the region and of the model; one row per predictor.

    sets: (sound, ctrl) -> prediction_sets(). The reading of the control predictors (ctrl) applies to the
    localizer and to the models together.
    """''')
r('''            for snd in ("conv", "raw"):
                jobs.setdefault((roi, tuple(select(R, roi, k, snd)), snd), []).append(k)
    args = [([by[s]["series"][c] for s, c in sel], [Dc[s] for s, _ in sel], [Dr[s] for s, _ in sel],
             [dict(bold=b, hp=h, sound=snd, corr=c)
              for b, h, c in product(("raw", "z"), (False, True), (True, False))]) for _, sel, snd in jobs]''',
'''            for snd, ctrl in sets:
                jobs.setdefault((roi, tuple(select(R, roi, k, snd, ctrl)), snd, ctrl), []).append(k)
    args = [([by[s]["series"][c] for s, c in sel], [sets[snd, ctrl][s] for s, _ in sel],
             [dict(bold=b, hp=h, sound=snd, corr=c, ctrl=ctrl)
              for b, h, c in product(("raw", "z"), (False, True), (True, False))]) for _, sel, snd, ctrl in jobs]''')
r("for ((roi, sel, _), keys), t in","for ((roi, sel, *_), keys), t in")
r('''sound=("conv", "raw"), corr=(True, False))''','''sound=("conv", "raw"), corr=(True, False), ctrl=("asis", "orth"))''')
open(p,'w').write(s)
E
python3 $TMPDIR/ed.py && cd ../.. && cat > $TMPDIR/dev.py <<'E'
import os,sys,time,pickle,resource
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, pandas as pd
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); power,rms=A.sound(F)
pairs=[("2gram.p","3gram.p",.84),("cfg.surp","freq",-.54),("cfg.surp","2gram.p",.45),("cfg.surp","3gram.p",.45),("cfg.td","cfg.bu",.43),("mg.bu","mg.td",.9)]
six=lambda D:[round(D.corr().loc[x,y],3) for x,y,_ in pairs]
D=A.predictors(a,power);B=A.predictors(a,power,orth=False)
c=a.copy(); t=c.off.notna(); c["freq"]=c.freq-c.freq[t].mean()
for n,d in dict(aa=D,ab=A.orth_controls(D),ba=B,bb=A.orth_controls(B),cent=A.predictors(c,power),centB=A.predictors(c,power,orth=False)).items(): print(n,six(d))
print(A.predictors(c,power).corr().loc["freq","rate"], D.corr().loc["freq","rate"])
mask=A.brain_mask();P,lab,XYZ=A.atlas()
t0=time.time()
R=A.extract(["18","39","43"],F=F,a=a,power=power,mask=mask,area=A.areas(P,lab,XYZ),XYZ=XYZ,centre=A.opercularis_centre(P,lab,XYZ))
print("extract",time.time()-t0, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
S={k:A.prediction_sets(R,a,power,orth=k[1]=="orth",convolve_sound=k[0]=="conv") for k in A.TABLE}
t0=time.time();G=A.grid(R,S);O=A.grid_outcomes(G);print("grid",time.time()-t0,len(G),len(O))
g=G[G["loc"]=="alone"].set_index([c for c in G.columns if c in("syn","roi","loc","pick","rule50","pole","heschl","mfg","bold","hp","sound","corr","ctrl")])
x,y=g.xs("asis",level="ctrl"),g.xs("orth",level="ctrl").reindex(g.xs("asis",level="ctrl").index)
print("alone, asis v orth: max |dp|",(x.p-y.p).abs().max(),(x.p_null-y.p_null).abs().max(),"flips",(x.sig1!=y.sig1).sum(),((x.p<A.ALPHA)!=(y.p<A.ALPHA)).sum())
E
date -u; executed/brennan-2016/.venv/bin/python $TMPDIR/dev.py; date -u
```

```
Thu Dec 31 04:56:38 UTC 2026
aa [np.float64(0.845), np.float64(-0.082), np.float64(0.425), np.float64(0.384), np.float64(0.42), np.float64(0.904)]
ab [np.float64(0.845), np.float64(-0.517), np.float64(0.425), np.float64(0.384), np.float64(0.42), np.float64(0.904)]
ba [np.float64(0.942), np.float64(0.866), np.float64(0.825), np.float64(0.825), np.float64(0.813), np.float64(0.941)]
bb [np.float64(0.942), np.float64(-0.213), np.float64(0.825), np.float64(0.825), np.float64(0.813), np.float64(0.941)]
cent [np.float64(0.845), np.float64(-0.436), np.float64(0.425), np.float64(0.384), np.float64(0.42), np.float64(0.904)]
centB [np.float64(0.942), np.float64(0.313), np.float64(0.825), np.float64(0.825), np.float64(0.813), np.float64(0.941)]
0.5396379588431807 0.9873046156508068
extract 22.013789653778076 2.758944
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "entries/brennan-2016/alice.py", line 699, in region_job
    t = roi_tests(ys, Ds, m["bold"], m["hp"], m["corr"])
  File "entries/brennan-2016/alice.py", line 549, in roi_tests
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cache.py <<'E'
import os,sys,time,pickle,resource
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/brennan-2016')
import alice as A
F=A.files(); people=A.table(F,"participants.tsv"); subs=[str(s) for s in people.participant_id]; have=[s for s in subs if A.pre_name(s) in F]
a=A.words(A.table(F,"code/annotations.tsv")); power,rms=A.sound(F)
mask=A.brain_mask();P,lab,XYZ=A.atlas(); t=time.time()
R=A.extract(have,F=F,a=a,power=power,mask=mask,area=A.areas(P,lab,XYZ),XYZ=XYZ,centre=A.opercularis_centre(P,lab,XYZ))
pickle.dump(dict(R=R,a=a,power=power,rms=rms,mask=mask,P=P,lab=lab,XYZ=XYZ,have=have),open(os.environ["TMPDIR"]+"/cache.pkl","wb"))
print(len(R),"extract s",time.time()-t,"child GB",resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
executed/brennan-2016/.venv/bin/python $TMPDIR/cache.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbed.py <<'E'
import json
p='entries/brennan-2016/reproduce_brennan_2016.ipynb'
nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def r(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(True)
# correlations
r('c20','''main, before = A.predictors(a, power), A.predictors(a, power, orth=False)
table = pd.DataFrame({"paper": [v for *_, v in pairs], "(a) after orthogonalisation": six(main), "(b) before": six(before),
    "variant: frequency too": six(A.orth_controls(main)), "variant: mid-volume": six(A.predictors(a, power, shift=1.0)),
    "variant: clitics added": six(A.predictors(a, power, clitics="host")),
''','''main, before = A.predictors(a, power), A.predictors(a, power, orth=False)
centred = a.assign(freq=a.freq - a.freq[a.off.notna()].mean())
# First letter: syntactic predictors (a) after or (b) before orthogonalisation. Second: word frequency (a) not
# orthogonal to Word Rate, (b) orthogonal, the readings of point (4) of fig4-cfg-surprisal-all-rois.
table = pd.DataFrame({"paper": [v for *_, v in pairs], "a, a": six(main), "a, b": six(A.orth_controls(main)),
    "b, a": six(before), "b, b": six(A.orth_controls(before)),
    "variant: mid-volume": six(A.predictors(a, power, shift=1.0)),
    "variant: clitics added": six(A.predictors(a, power, clitics="host")),
    "variant: frequency centred over words": six(A.predictors(centred, power)),
''')
r('c20','table.columns[1:3]','table.columns[1:5]')
r('c20','''print(c, "within''','''print("reading", c, "within''')
# regions
r('c23','''        within=abs(n[str(m)] - paper_n[roi]) <= .1 * paper_n[roi],
''','''        within=abs(n[str(m)] - paper_n[roi]) <= .1 * paper_n[roi],
        controls_orthogonal=len(A.select(R, roi, m, ctrl="orth")),
        within_orth=abs(len(A.select(R, roi, m, ctrl="orth")) - paper_n[roi]) <= .1 * paper_n[roi],
''')
r('c23','sound_not_convolved=len(A.select(R, roi, m, "raw")), fewest=min(n.values()), most=max(n.values()),\n        variant_frequency_orthogonal=len(A.select(R, roi, dict(m, loc="orth"))),\n        variant_mid_volume=len(A.select(R, roi, dict(m, loc="mid")))))',
 'sound_not_convolved=len(A.select(R, roi, m, "raw")),\n        orthogonal_and_sound_not_convolved=len(A.select(R, roi, m, "raw", "orth")),\n        variant_mid_volume=len(A.select(R, roi, dict(m, loc="mid")))))')
r('c23','''    n = {str(k): len(A.select(R, roi, k)) for k in ks}
    m = A.main_key(roi)
''','''    m = A.main_key(roi)
    n = {str(k): len(A.select(R, roi, k)) for k in ks}
''')
r('c23','''for roi in A.ROIS:
    print(roi, [(*[v for v in k.values() if v and v != "max"], len(A.select(R, roi, k))) for k in A.region_keys(roi) if k["pick"] == "max"])
best = {roi: max(A.region_keys(roi), key=lambda k: -abs(len(A.select(R, roi, k)) - paper_n[roi])) for roi in A.ROIS}
print("\\nBest reading for each region taken separately:", {r: len(A.select(R, r, k)) for r, k in best.items()})
''','''every = {}
for roi in A.ROIS:
    for k in A.region_keys(roi):
        if k["pick"] == "max":
            for c in ("asis", "orth") if k["loc"] == "full" else ("asis",):
                every.setdefault(roi, {})[(k["loc"] if k["loc"] == "alone" else c, *[v for n, v in k.items() if v and n not in ("loc", "pick")])] = len(A.select(R, roi, k, ctrl=c))
    print(roi, [(*k, v) for k, v in every[roi].items()])
print("\\nFewest and most, by covariates (asis: controls not orthogonal, orth: orthogonal, alone: Word Rate alone):")
for roi in A.ROIS:
    print(f"  {roi} (paper {paper_n[roi]}):", {c: (min(v), max(v)) for c in ("asis", "orth", "alone") for v in [[x for k, x in every[roi].items() if k[0] == c]]})
print("Regions within 10% when one set of rules is used throughout:")
from itertools import product
hits = {}
for c, rule, pole, hes, mfg in product(("asis", "orth", "alone"), ("sum", "one"), ("pole", "nopole"), ("centre", "edge"), ("whole", "half")):
    pick = dict(LATL=(c, rule, pole, hes), RATL=(c, rule, pole, hes), LIFG=(c, rule), LPTL=(c, rule, hes), LIPL=(c, rule), LPreM=(c, mfg))
    hits.setdefault(c, []).append(sum(abs(every[r_][k] - paper_n[r_]) <= .1 * paper_n[r_] for r_, k in pick.items()))
print(" ", {c: f"{min(v)} to {max(v)} of 6" for c, v in hits.items()})
''')
# models
r('c26','''D = A.prediction_sets(R, a, power)
Draw = A.prediction_sets(R, a, power, convolve_sound=False)
M = A.variant(R, D)
''','''sets = {k: A.prediction_sets(R, a, power, orth=k[1] == "orth", convolve_sound=k[0] == "conv") for k in A.TABLE}
D = sets["conv", "asis"]
M = A.variant(R, D)                                          # reading (a) of the control predictors
Mb = A.variant(R, sets["conv", "orth"], "orth")              # reading (b), in the localizer and the models
''')
r('c26','G = A.grid(R, D, Draw)','G = A.grid(R, sets)')
r('c26','''V = {"main": M,
''','''same = A.variant(R, sets["conv", "orth"])                    # regions of (a), models of (b)
print("Same regions, controls orthogonal or not: largest change in a nested p", max(float((same[r_].p - M[r_].p).abs().max()) for r_ in A.ROIS),
      "; in a single-predictor coefficient", max(float((same[r_].b1 - M[r_].b1).abs().max()) for r_ in A.ROIS))
V = {
''')
r('c26','''     "frequency and breaks orthogonal": A.variant(R, A.prediction_sets(R, a, power, orth=True), "orth"),
''','''     "mid-volume sampling, controls orthogonal": A.variant(R, A.prediction_sets(R, a, power, orth=True, shift=1.0), "orth_mid"),
''')
s=''.join(C['c26']['source']); i=s.index('def show('); C['c26']['source']=(s[:i]+'''READ = {"asis": "Reading (a), frequency and breaks not orthogonal to Word Rate (adopted)", "orth": "Reading (b), both orthogonal to Word Rate"}

def show(title, roi_list, syn, single=False):
    for ctrl, T in (("asis", M), ("orth", Mb)):
        print(f"{READ[ctrl]}. {title}")
        for roi in roi_list:
            t = T[roi]
            print(f"  {roi} (n = {t.n.iloc[0]})")
            for s in syn:
                q = t.loc[s]
                g = G[(G.roi == roi) & (G.syn == s) & (G.ctrl == ctrl)]
                if single:
                    print(f"    {s:9s} b {q.b1:+.3f} [{q.lo:+.3f}, {q.hi:+.3f}] {'*' if q.sig1 else ' '}   "
                          f"significant in {g.sig1.mean():4.0%} of readings, positive in {(g.b1 > 0).mean():4.0%}")
                else:
                    print(f"    {s:9s} (a) chi2 {q.chi2:6.2f} p {q.p:.5f} b {q.b:+.3f} {'*' if q.p < A.ALPHA else ' '}   (b) chi2 {q.chi2_step:6.2f} "
                          f"p {q.p_step:.5f} b {q.b_step:+.3f} {'*' if q.p_step < A.ALPHA else ' '}   significant in "
                          f"{(g.p < A.ALPHA).mean():4.0%} / {(g.p_step < A.ALPHA).mean():4.0%} of readings")

def verdict(c):
    share = lambda o: {k: f"{v:.1%}" for k, v in o[c].value_counts(normalize=True).items()}
    print("\\nOutcome, comparison orders (a), (b):")
    for ctrl, T in (("asis", M), ("orth", Mb)):
        print(f"  {READ[ctrl]}: {A.judge(T)[c]}, {A.judge(T, 'p_step', 'b_step')[c]}")
        print("    over its joint readings:", share(O[O.ctrl == ctrl]))
    print("  over all joint readings:", share(O))
    print("Variants of the adopted reading, orders (a), (b):")
    for k, t in V.items():
        print(f"  {k}: {A.judge(t)[c]}, {A.judge(t, 'p_step', 'b_step')[c]}")
''').splitlines(True)
r('c43','''for s in ("3gram.l", "2gram.p"):
    g = G[(G.roi == "LATL") & (G.syn == s)]
    print(f"  {s}: p {M['LATL'].p_null[s]:.4f}; below 0.0083 in {(g.p_null < A.ALPHA).mean():.0%} of readings")''',
'''for ctrl, T in (("asis", M), ("orth", Mb)):
    for s in ("3gram.l", "2gram.p"):
        g = G[(G.roi == "LATL") & (G.syn == s) & (G.ctrl == ctrl)]
        print(f"  controls {ctrl}, {s}: p {T['LATL'].p_null[s]:.5f}; below 0.0083 in {(g.p_null < A.ALPHA).mean():.0%} of readings")''')
r('c49','("order", "loc",','("order", "ctrl", "loc",')
# whole brain
s=''.join(C['c76']['source']); i=s.index('readings = ['); j=s.index('W = {}')
C['c76']['source']=(s[:i]+'''main, orth, mid = "main: sound convolved, 2 mm", "controls orthogonal, sound convolved, 2 mm", "variant: mid-volume sampling, 2 mm"
main3, no53 = "sound convolved, 3 mm", "variant: without sub-53, 2 mm"
readings = [(main, "full", 2, ()), ("sound not convolved, 2 mm", "nosconv", 2, ()),
            (main3, "full", 3, ()), ("sound not convolved, 3 mm", "nosconv", 3, ()),
            (orth, "orth", 2, ()), ("controls orthogonal, sound not convolved, 2 mm", "orth_nosconv", 2, ()),
            ("controls orthogonal, sound convolved, 3 mm", "orth", 3, ()),
            ("controls orthogonal, sound not convolved, 3 mm", "orth_nosconv", 3, ()),
            (mid, "mid", 2, ()), ("variant: mid-volume sampling, controls orthogonal, 2 mm", "orth_mid", 2, ()),
            (no53, "full", 2, ("53",)), ("variant: without sub-53, controls orthogonal, 2 mm", "orth", 2, ("53",))]
'''+s[j:]).splitlines(True)
r('c76','g0 = W[readings[0][0]][0]','g0 = W[main][0]')
r('c76','title=readings[0][0], top=8','title=main, top=8')
r('c77','''("Word Rate, main", readings[0][0], "rate"), ("Word Rate,\\nmid-volume", readings[4][0], "rate"),
         ("Word Rate, frequency\\northogonal", readings[5][0], "rate"), ("2gram.p, main", readings[0][0], "2gram.p")''',
'''("Word Rate, reading (a)", main, "rate"), ("Word Rate, reading (b),\\ncontrols orthogonal", orth, "rate"),
         ("Word Rate, variant,\\nmid-volume", mid, "rate"), ("2gram.p, reading (a)", main, "2gram.p")''')
r('c79','''clusters("rate")
print("With frequency and breaks orthogonal to Word Rate as well:")
clusters("rate", signs=(1,), title=readings[5][0])
print("Sampled at mid-volume:")
clusters("rate", signs=(1,), title=readings[4][0])''','''print("Reading (a) of point (4), frequency and breaks not orthogonal to Word Rate:")
clusters("rate")
print("Reading (b), both orthogonal to Word Rate:")
clusters("rate", title=orth)
print("Variant, reading (a) sampled at mid-volume:")
clusters("rate", signs=(1,), title=mid)''')
r('c85','(readings[0][0], readings[2][0], readings[6][0])','(main, main3, no53)')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp entries/brennan-2016/reproduce_brennan_2016.ipynb $TMPDIR/orig.ipynb; head -c 300 entries/brennan-2016/reproduce_brennan_2016.ipynb; python3 $TMPDIR/nbed.py && git diff --stat -- entries; grep -n "readings\[" entries/brennan-2016/reproduce_brennan_2016.ipynb
```

```
23 extract s 159.4285888671875 child GB 3.294704
Thu Dec 31 05:00:33 UTC 2026
```

```
Exit code 1
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c00",
   "metadata": {},
   "source": [
    "# Reproducing Brennan et al. (2016) from OpenNeuro ds002322\n",
    "\n",
    "**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic\n",
    "structure correl entries/brennan-2016/alice.py                     |  56 +++++----
 entries/brennan-2016/reproduce_brennan_2016.ipynb | 143 ++++++++++++++--------
 2 files changed, 124 insertions(+), 75 deletions(-)
```

**Agent**

The cache is ready and the notebook edits are in. Next I'll run the region half and the whole-brain half from the cache at the same time, using the notebook's own cells and staying within the 4 CPUs.

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
import os,sys,time,pickle,json,io
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MPLBACKEND"]="Agg"
sys.path.insert(0,'entries/brennan-2016')
import alice as A
which,workers=sys.argv[1],int(sys.argv[2])
nb=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb')); C={c['id']:''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'}
g0_=A.grid; A.grid=lambda R,s,workers_=0: g0_(R,s,workers)
ns={}
src=C['c01'].split('\nprint(f"{A.DATASET}')[0]; exec(src,ns)
ns.update(pickle.load(open(os.environ["TMPDIR"]+"/cache.pkl","rb"))); ns.update(io=io)
ids=[i for i in C if i in dict(roi="c20 c23 c26 c27 c30 c33 c36 c39 c43 c46 c49 c52 c55 c58 c61 c64 c67 c70 c73",wb="c76 c77 c79 c82 c85 c88 c91 c94 c97")[which].split()]
for i in ids:
    t=time.time(); print("#####",i,flush=True); exec(compile(C[i],i,'exec'),ns); print(f"[{i} {time.time()-t:.1f}s]",flush=True)
E
PY=executed/brennan-2016/.venv/bin/python
($PY $TMPDIR/cells.py roi 3 > $TMPDIR/roi.txt 2>&1 &  $PY $TMPDIR/cells.py wb 1 > $TMPDIR/wb.txt 2>&1 & wait)
date -u; grep -h "^\[c\|Error" $TMPDIR/roi.txt $TMPDIR/wb.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/roi.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/wb.txt
```

```
Thu Dec 31 05:03:08 UTC 2026
[c20 0.2s]
[c23 0.1s]
[c26 140.1s]
[c27 0.3s]
[c30 0.0s]
[c33 0.1s]
[c36 0.1s]
[c39 0.1s]
[c43 0.0s]
[c46 0.0s]
[c49 0.0s]
[c52 0.0s]
[c55 0.0s]
[c58 0.0s]
[c61 0.0s]
[c64 0.0s]
[c67 0.0s]
[c70 0.1s]
[c73 0.0s]
[... 9 more lines not kept]
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/br81xurvh.txt

Preview (first 2KB):
##### c20
                    paper   a, a   a, b   b, a   b, b  variant: mid-volume  variant: clitics added  variant: frequency centred over words  words, no convolution
2gram.p ~ 3gram.p    0.84  0.845  0.845  0.942  0.942                0.844                   0.847                                  0.845                  0.869
cfg.surp ~ freq     -0.54 -0.082 -0.517  0.866 -0.213               -0.082                  -0.007                                 -0.436                 -0.733
cfg.surp ~ 2gram.p   0.45  0.425  0.425  0.825  0.825                0.423                   0.468                                  0.425                  0.261
cfg.surp ~ 3gram.p   0.45  0.384  0.384  0.825  0.825                0.383                   0.428                                  0.384                  0.244
cfg.td ~ cfg.bu      0.43  0.420  0.420  0.813  0.813                0.420                   0.492                                  0.420                  0.021
mg.bu ~ mg.td        0.90  0.904  0.904  0.941  0.941                0.903                   0.909                                  0.904                  0.761
reading a, a within 10% of the paper: 4 of 6
reading a, b within 10% of the paper: 5 of 6
reading b, a within 10% of the paper: 1 of 6
reading b, b within 10% of the paper: 1 of 6
[c20 0.2s]
##### c23
Participants with a region, of 23:
  roi  paper  main  within  controls_orthogonal  within_orth  word_rate_alone  sound_not_convolved  orthogonal_and_sound_not_convolved  variant_mid_volume
[... 5 more lines not kept]
```

```
##### c76
Voxel size written (mm), smoothing (mm), batch steps -> participants: {((2, 2, 2), (3, 3, 3), 5): 23}
{'rate': {'voxels': 222258, 'fwhm_mm': [8.5, 8.5, 7.8], 't': (-5.86, 5.73)}, 'freq': {'voxels': 222258, 'fwhm_mm': [8.5, 8.6, 7.8], 't': (-6.0, 5.74)}, '2gram.p': {'voxels': 222258, 'fwhm_mm': [8.1, 8.3, 7.7], 't': (-6.99, 6.82)}, 'cfg.surp': {'voxels': 222258, 'fwhm_mm': [8.4, 8.5, 7.7], 't': (-6.9, 5.36)}, 'mg.td': {'voxels': 222258, 'fwhm_mm': [8.0, 8.0, 7.2], 't': (-5.06, 5.63)}}
[c76 28.4s]
##### c77
Side views, front to the right. Largest t plotted: {'Word Rate, reading (a)': 5.73, 'Word Rate, reading (b), controls orthogonal': 5.98, 'Word Rate, variant, mid-volume': 6.59, '2gram.p, reading (a)': 6.82} ; scale from 3.5 to 7
[c77 0.1s]
##### c79
Reading (a) of point (4), frequency and breaks not orthogonal to Word Rate:
  rate + at voxel p < 0.001, 50 voxels or more: 2 clusters
    k    63  corrected p 0.108  t 5.73  at (-58, -12, -8)  mostly Left_Middle_Temporal_Gyrus_posterior_division
    k    56  corrected p 0.163  t 5.23  at (-56, 30, 4)  mostly Left_Inferior_Frontal_Gyrus_pars_triangularis
  rate - at voxel p < 0.001, 50 voxels or more: 2 clusters
    k    81  corrected p 0.0384  t 5.17  at (-16, -70, 22)  mostly Left_Precuneous_Cortex
    k    58  corrected p 0.145  t 4.25  at (4, -60, 50)  mostly Right_Precuneous_Cortex
Reading (b), both orthogonal to Word Rate:
  rate + at voxel p < 0.001, 50 voxels or more: 5 clusters
    k   936  corrected p 1.69e-14  t 5.98  at (-50, -66, -4)  mostly Left_Middle_Temporal_Gyrus_temporooccipital_part
    k   451  corrected p 1.43e-08  t 5.26  at (-54, 22, 36)  mostly Left_Middle_Frontal_Gyrus
    k   198  corrected p 0.00014  t 4.99  at (-56, -20, -14)  mostly Left_Middle_Temporal_Gyrus_posterior_division
[... 227 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d880bd8a-81b8-4aa1-931d-b9cdf88dd74e/tool-results/br81xurvh.txt",
 "offset": 14
}
```

```
14	##### c23
15	Participants with a region, of 23:
16	  roi  paper  main  within  controls_orthogonal  within_orth  word_rate_alone  sound_not_convolved  orthogonal_and_sound_not_convolved  variant_mid_volume
17	 LATL     23    21    True                   21         True               22                   22                                  22                  23
18	 RATL     22    21    True                   17        False               22                   22                                  21                  22
19	 LIFG     21    16   False                   12        False               12                   16                                  17                  17
20	 LPTL     24    16   False                   19        False               21                   17                                  20                  17
21	 LIPL     24    15   False                   19        False               20                   16                                  20                  17
22	LPreM     24    11   False                   20        False               16                   10                                  19                   8
23	
24	Every reading (covariates, then the anatomical rules; the choice among peaks cannot change a count):
25	LATL [('asis', 'sum', 'pole', 'centre', 21), ('orth', 'sum', 'pole', 'centre', 21), ('asis', 'sum', 'pole', 'edge', 20), ('orth', 'sum', 'pole', 'edge', 20), ('asis', 'sum', 'nopole', 'centre', 18), ('orth', 'sum', 'nopole', 'centre', 21), ('asis', 'sum', 'nopole', 'edge', 15), ('orth', 'sum', 'nopole', 'edge', 20), ('asis', 'one', 'pole', 'centre', 19), ('orth', 'one', 'pole', 'centre', 20), ('asis', 'one', 'pole', 'edge', 18), ('orth', 'one', 'pole', 'edge', 19), ('asis', 'one', 'nopole', 'centre', 12), ('orth', 'one', 'nopole', 'centre', 14), ('asis', 'one', 'nopole', 'edge', 6), ('orth', 'one', 'nopole', 'edge', 11), ('alone', 'sum', 'pole', 'centre', 22), ('alone', 'sum', 'pole', 'edge', 22), ('alone', 'sum', 'nopole'
[... 606 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json,yaml,re,sys
nbp='entries/brennan-2016/reproduce_brennan_2016.ipynb'; rp='attempts/brennan-2016-01.yaml'
nb=json.load(open(nbp)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def r(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
raw=open(rp).read(); rec=yaml.safe_load(raw)
O={o['claim']:o for o in rec['outcomes']}
B="with frequency and breaks orthogonal to Word Rate (reading (b))"
T={
'table1-roi-timecourse-counts':("Partially reproduced.","In the adopted reading, with frequency and breaks not orthogonal to Word Rate, LATL (21 against 23) and RATL (21 against 22) are within 10%, and LIFG (16 against 21), LPTL (16 against 24), LIPL (15 against 24) and LPreM (11 against 24) are below. With both orthogonal, reading (b), the counts are 21, 17, 12, 19, 19 and 20, and only LATL is within 10%. With Word Rate alone they are 22, 22, 12, 21, 20 and 16, and two are. No set of rules gives more than two of six under any covariates, and some give none. LIFG, LPTL, LIPL and LPreM never come within 10%; the most found are 17, 21, 20 and 20. There are 23 participants here and 26 in the paper. The authors picked peaks by eye, and their coordinates (Table S1) were not available."),
'predictor-correlations':("Partially reproduced.","No combination of readings gives all six values. With the syntactic predictors orthogonal to Word Rate and word frequency not, four of six are within 10% of the paper: 0.845 against 0.84, 0.425 against 0.45, 0.420 against 0.43 and 0.904 against 0.90. cfg.surp with word frequency is then -0.082 against -0.54. With word frequency orthogonal too it is -0.517, within 10%, and five of six agree. cfg.surp with 3gram.p is 0.384 against about 0.45 either way. Before the syntactic predictors are orthogonalised one of six agrees. If word frequency is only centred over words, a variant, its correlation with cfg.surp is -0.436."),
'fig4-cfg-surprisal-all-rois':("Partially reproduced.","In the adopted reading CFG surprisal has an interval that excludes zero in four of six regions, LATL, RATL, LPTL and LPreM, but the coefficient is negative in RATL and LPreM. It is not significant in LIFG or LIPL. "+B[0].upper()+B[1:]+" it is significant, and positive, in LATL and LPTL only. No joint reading gives all six regions; 97.7% give some under (a) and 98.2% under (b)."),
'fig4-pos-ngrams-four-rois':("Partially reproduced.","Of the eight tests two are significant in the adopted reading, 2gram.p and 3gram.p in LPTL, both positive. "+B[0].upper()+B[1:]+" two are as well, 2gram.p in LATL and in LPTL. No joint reading gives all eight. In LPreM, where the paper mentions no effect, both are significant and negative in the adopted reading; under (b) both are in LIPL, and 3gram.p is in LPreM, all negative."),
'fig4-cfg-node-counts-latl-lptl':("Partially reproduced.","In the adopted reading cfg.td is significant in LATL (+0.411). Neither count is significant in LPTL, and cfg.bu is significant and negative in LIFG and LIPL, where the paper finds nothing. "+B[0].upper()+B[1:]+" it is the other way round: cfg.td is significant in LPTL (+0.705) and neither count is in LATL, with effects in RATL, LIFG and LIPL too. No joint reading reproduces the claim; 91.8% give it in part under (a) and all do under (b)."),
'fig4-mg-node-counts-four-rois':("Partially reproduced.","In the adopted reading both MG node counts are significant and positive in LATL, and neither is in RATL, LIFG or LPTL. "+B[0].upper()+B[1:]+" at least one is significant in each of the four regions, which would be reproduced, though both counts are also significant in LPreM. That result is not steady: 3.1% of the joint readings under (b) give all four regions, and none under (a). Clitics added to the word before, a variant, gives them too."),
'table1-latl-markov':("Not reproduced, resting on an assumption.","In the adopted reading neither 3gram.l (p = 0.068 in order (a), 0.123 in (b)) nor 2gram.p (0.205 and 0.155) reaches 0.0083, and added directly to the null model neither does (0.123 and 0.155). "+B[0].upper()+B[1:]+" both do in both orders (3gram.l p = 0.0029 and 0.0028, with a negative coefficient; 2gram.p 0.0006 and 0.0007) and directly against the null model, which would be reproduced. The joint readings disagree within each: under (a) 52.9% give neither, 32.4% one and 14.6% both, and under (b) 41.0%, 40.2% and 18.8%."),
'table1-latl-cfg':("Partially reproduced.","In the adopted reading, in order (a), adding cfg.td improves the fit in LATL (chi-square 11.84, p = 0.0006) and adding cfg.surp does not (2.49, p = 0.115). In order (b) neither passes 0.0083 (p = 0.0114 and 0.0110). "+B[0].upper()+B[1:]+" it is cfg.surp that passes (13.29, p = 0.0003) and cfg.td that does not (0.17, p = 0.676), so one of the two holds either way, but not the same one. Under (a) 53.8% of the joint readings give one, 39.5% neither and 6.7% both; under (b) 54.3%, 38.1% and 7.6%."),
'table1-latl-mg':("Reproduced, but fragile.","In the adopted reading adding mg.td improves the fit in LATL in both orders (chi-square 7.64, p = 0.0057, and 15.65, p = 0.00008), with positive coefficients. "+B[0].upper()+B[1:]+" it does not (p = 0.073 and 0.086), which would be not reproduced. Few of the joint readings give this result, 4.1% under (a) and 2.9% under (b). Of those 144 readings 140 take order (b) of the comparisons, and most take the summed 50% rule with the temporal pole, sound convolved, and predictors not filtered. This is weak support for the claim."),
'table1-ratl-pos-bigram-cfg-surprisal':("Not reproduced.","In the adopted reading no predictor passes 0.0083 in RATL. The nearest is cfg.surp (p = 0.016 in order (a)), with a negative coefficient. "+B[0].upper()+B[1:]+" 2gram.p (p = 0.215) and cfg.surp (0.511) do not pass either, and 3gram.p and cfg.td, which the paper does not find, do. No joint reading gives all of the claim; 49.2% give part of it under (a) and 24.4% under (b)."),
'table1-lifg-markov':("Partially reproduced.","In the adopted reading, in order (a), one of three additions passes in LIFG, 3gram.l (chi-square 8.15, p = 0.0043), with a negative coefficient. In order (b) it just misses (p = 0.0085). 2gram.l (p = 0.090) and 2gram.p (p = 0.343) do not pass. "+B[0].upper()+B[1:]+", with 12 timecourses in place of 16, none passes (p = 0.032, 0.013 and 0.366), which would be not reproduced. No joint reading gives all three; 56.2% give some under (a) and 69.5% under (b)."),
'table1-lifg-no-hierarchical':("Not reproduced.","In LIFG adding cfg.bu (chi-square 17.18, p = 0.00003, negative) and cfg.td (13.66, p = 0.0002, positive) both improve the fit in the adopted reading, and also in order (b). The two MG counts and cfg.surp do not pass (cfg.surp p = 0.050, mg.td p = 0.022). "+B[0].upper()+B[1:]+" cfg.td still does (13.26, p = 0.0003) in order (a), the paper's test, and nothing does in order (b). 29.7% of the joint readings under (a) and 39.8% under (b) find no such effect, as the paper does."),
'table1-lptl-markov':("Partially reproduced.","In the adopted reading 2gram.l (chi-square 13.24, p = 0.0003) and 3gram.l (7.63, p = 0.0058, negative) improve the fit in LPTL. 2gram.p (6.64, p = 0.00997) would pass without the correction but not with it. "+B[0].upper()+B[1:]+" only 2gram.p passes (7.16, p = 0.0075). Under (a) 84.4% of the joint readings give part of the claim and 4.7% all of it, and under (b) 82.0% and 7.8%."),
'table1-lptl-cfg':("Not reproduced, resting on an assumption.","In the adopted reading neither cfg.surp (p = 0.226) nor cfg.td (p = 0.026) passes 0.0083 in LPTL in order (a), and neither does in order (b). "+B[0].upper()+B[1:]+" cfg.td passes in order (a) (chi-square 13.20, p = 0.0003; cfg.surp p = 0.026), which would be partially reproduced, and both pass in order (b) (cfg.surp p = 0.0045, cfg.td p = 0.0019), which would be reproduced. Under (a) 50.8% of the joint readings give one of the two and none gives both; under (b) 86.7% give one and 4.7% both."),
'table1-lptl-mg':("Not reproduced.","In LPTL adding mg.bu (p = 0.492) or mg.td (p = 0.750) does not improve the fit in the adopted reading, and neither does "+B+" (0.575 and 0.972). The coefficients are positive. No joint reading and no variant finds either effect."),
'table1-lipl-lprem-cfg-surprisal-only':("Not reproduced.","In the adopted reading adding cfg.surp improves the fit in neither LIPL (p = 0.215) nor LPreM (p = 0.355), and cfg.bu does in LIPL (chi-square 22.68), with a negative coefficient. "+B[0].upper()+B[1:]+" cfg.surp does not either (p = 0.851 and 0.072), and 2gram.p and cfg.bu do in LIPL and mg.bu in LPreM. Under (a) 78.9% of the joint readings agree, 19.5% give part of the claim and 1.6% all of it; under (b) 74.2%, 24.2% and 1.6%."),
'table1-mg-absent-outside-left-temporal':("Reproduced, resting on an assumption.","In the adopted reading neither MG count improves the fit in RATL, LIFG, LIPL or LPreM. The smallest p-values are 0.022 (mg.td in LIFG) and 0.024 (mg.td in LPreM), against 0.0083. "+B[0].upper()+B[1:]+", where LPreM has 20 timecourses in place of 11, mg.bu does improve the fit there (chi-square 14.11, p = 0.0002, positive), which would be not reproduced. 62.7% of the joint readings under (a) and 63.3% under (b) find no effect. An absence is easier to find with the few timecourses available here (11 to 21)."),
'fig5-word-rate-localizer':("Not reproduced, resting on assumptions.","The outcome turns on open point (4). In the adopted reading, with frequency and breaks not orthogonal to Word Rate, two positive clusters pass the voxel threshold, one in the left temporal lobe (63 voxels) and one in the left frontal lobe (56), and neither survives cluster correction (p = 0.108 and 0.163). "+B[0].upper()+B[1:]+" five positive clusters survive, all on the left, of 100 to 936 voxels, in the temporal and frontal lobes among others, as in the paper's Figure 5. That would be reproduced, and it holds with sound convolved or not, at 2 and 3 mm, and without sub-53. Sampling at the middle of each volume, a variant, also gives left temporal and left frontal clusters under (a)."),
'fig5-pos-bigram-posterior-temporal':("Reproduced.",None),
'fig5-pos-bigram-fusiform':("Reproduced.",None),
'whole-brain-no-cfg-mg-effects':("Not reproduced.",None),
'fig5-cfg-surprisal-uncorrected-trends':("Not reproduced.",None),
'whole-brain-mg-no-clusters-liberal':("Not reproduced.",None),
'whole-brain-frequency-lifg':("Reproduced.",None)}
SAME="Reading (b) of the control predictors gives the same outcome at each voxel size and sound setting, as it leaves the tested effect almost unchanged."
Q="Question for the paper's authors. What were the region centres (Table S1), the scale of the BOLD timecourses, and the filtering of the predictors, and were word frequency and breaks orthogonal to Word Rate? The passages are Methods 2.4.2, 2.4.3 and 2.5; the shares above show how the readings differ."
A0="What the reader's answer changed. "
same_o="The outcome is the same as before the answer."
def ans(c):
    if c=='table1-roi-timecourse-counts': return A0+"The criterion now applies both readings to the localizer with the other non-syntactic predictors. Reading (b), a variant before, is now a full reading, run with every anatomical rule. The outcome is the same as before, because the adopted reading is (a)."
    if c=='predictor-correlations': return A0+"The criterion now names the two readings for word frequency, so -0.517 counts as a value under a reading, where before it was a variant. Five of six values is then the most any combination reaches, where it was four. The outcome is the same as before."
    if c=='fig5-word-rate-localizer': return A0+"The criterion now lists the choice as open point (4), so the map with frequency and breaks orthogonal, a variant before, is a full reading. The outcome stays not reproduced because reading (a) is adopted. Under (b) it would be reproduced."
    base=A0+"The criterion of fig4-cfg-surprisal-all-rois, which this claim uses, now gives two readings of the control predictors in its point (4), and both are run"
    if c=='fig4-cfg-surprisal-all-rois': base=A0+"Point (4) of this criterion now gives two readings of the control predictors, and both are run"
    return base+(", in the localizer and the models. " if not c.startswith(('whole','fig5')) else ", in the whole brain model. ")+same_o
DA="Assumption. Word frequency and prosodic breaks are not made orthogonal to Word Rate, reading (a) of open point (4). The criterion says that the wording of Methods 2.4.2 ('We orthogonalize all syntactic predictors against this baseline') favours it, and it was the main reading before any outcome was seen. The r of -0.54 in Methods 2.5 speaks for reading (b), which is run and gives another outcome."
DS="Word frequency and prosodic breaks are not made orthogonal to Word Rate, reading (a) of point (4) of fig4-cfg-surprisal-all-rois. Reading (b) is run and gives the same outcome."
cell_of={}
ids=[c['id'] for c in nb['cells']]
for i,c in enumerate(nb['cells']):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): cell_of[t[6:]]=ids[i+1]
for c,(op,txt) in T.items():
    i=cell_of[c]; assert src(i).startswith('**Result: '),(c,i)
    o=O[c]
    if txt is None:
        s=src(i).rstrip()+" "+SAME; put(i,s)
        o['notes']=o['notes'].rstrip()+" "+SAME+" "+ans(c)
        o['deviations'].insert(4,DS); continue
    put(i,f"**Result: {op}** {txt}")
    if c=='table1-roi-timecourse-counts': q="Question for the paper's authors. Which covariates did the single participant localizer have, were frequency and breaks orthogonal to Word Rate in it, and what were the centres in Table S1?"
    elif c=='predictor-correlations': q="Question for the paper's authors. Was word frequency made orthogonal to Word Rate, as r = -0.54 suggests? Methods 2.4.2 says so for 'all syntactic predictors' and is silent on word frequency."
    elif c=='fig5-word-rate-localizer': q="With sound not convolved, under (a), the temporal cluster alone survives (130 voxels), which would be partially reproduced; at 3 mm none does. Question for the paper's authors. Where in the volume were predictors sampled, and were frequency and breaks orthogonal to Word Rate?"
    elif c=='table1-lptl-mg': q=""
    else: q=Q
    o['notes']=' '.join(x for x in (txt,q,ans(c)) if x)
    D=o['deviations']
    if c=='predictor-correlations': D.append("Word frequency is taken as events at word offsets convolved with the HRF, as the criterion of fig4-cfg-surprisal-all-rois assumes. All four combinations of the readings are run and give the same outcome. The measured values are those of the first, syntactic predictors orthogonal and word frequency not.")
    elif c=='fig5-word-rate-localizer': D.append(DA)
    else:
        n=0
        for k,d in enumerate(D):
            if 'the outcome is that of the first reading listed' in d:
                assert 'correlated random effects)' in d
                D[k]=d.replace('correlated random effects)','correlated random effects, word frequency and prosodic breaks not orthogonal to Word Rate)'); n+=1
        assert n==1,c
# findings
F=rec['findings']
f=[x for x in F if x['kind']=='paper_inconsistency'][0]
f['statement']="Methods 2.4.2 says the syntactic predictors were made orthogonal to Word Rate, and does not say how word frequency was treated. The reported correlation of cfg.surp with word frequency (-0.54) is matched with the authors' values when frequency is made orthogonal too (-0.52), and not when it is left as it is (-0.08) or only centred over words (-0.44). To the authors, was this done for word frequency and prosodic breaks? It changes what Word Rate measures in the localizer and the whole brain model. With it the Word Rate map has left temporal and left frontal clusters, as in Figure 5, and without it no positive cluster survives correction."
m=[x for x in F if x['kind']=='methods_unavailable']
m[0]['statement']="To the authors, where in each volume were the predictors sampled? Figure 2 says only 'sampled at 0.5 Hz'. With word frequency and breaks not orthogonal to Word Rate, sampling at the start of the volume leaves the Word Rate map with no significant positive cluster, and sampling at the middle gives left temporal and left frontal ones, as in Figure 5."
a="which model each comparison in Table 1 is made against. Over the 2048 joint readings here"
assert a in m[1]['statement']
m[1]['statement']=m[1]['statement'].replace(a,"whether word frequency and breaks were made orthogonal to Word Rate, and which model each comparison in Table 1 is made against. Over the 4096 joint readings here, each in two comparison orders").replace("whether sound power was convolved, and whether","whether sound power was convolved, whether")
class D_(yaml.SafeDumper): pass
out=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=105)
if '--rt' in sys.argv: print("roundtrip same:",yaml.safe_dump(yaml.safe_load(raw),sort_keys=False,allow_unicode=True,width=105)==raw)
open(rp,'w').write(out)
# other notebook text
r('c00','''"sampled at 0.5 Hz"). Every other reading was run too and is shown. No random numbers are drawn, so no
seed is used.''','''"sampled at 0.5 Hz"). Every other reading was run too and is shown. No random numbers are drawn, so no
seed is used.

**After a reader's answer.** The claims file first said that only the syntactic predictors were made
orthogonal to Word Rate. A reader found that this said more than the paper does. Point (4) of
`fig4-cfg-surprisal-all-rois` now gives two readings for word frequency and prosodic breaks: (a) not
orthogonal to Word Rate, which the criterion says the wording favours, and (b) both orthogonal. Reading (b),
a variant before, is now run through the localizer, the region models and the whole brain model.
Reading (a) stays the adopted one. It was the main reading before any outcome was seen, and changing it
now would be a choice made with the results in view. It is an assumption wherever (b) gives another outcome.''')
s=src('c25'); r('c25','and correlation of the random effects.','correlation of the random effects, and the control predictors orthogonal to Word Rate or not (in\nthe localizer and the models together).')
r('c26','print(f"{READ[ctrl]}. {title}")','print(f"{READ[ctrl]}; the first reading of every other point{title.removeprefix(\'Main reading\')}")')
r('c26','print("Variants of the adopted reading, orders (a), (b):")','print("Variants, orders (a), (b); controls not orthogonal unless said:")')
s=src('c99')
def rr(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rr('''2048 joint readings with each outcome.''','''4096 joint readings with each outcome, for each reading of the control predictors.''')
i=s.index('The steadiest are'); j=s.index('Differences from the paper')
s=s[:i]+'''The steadiest are that adding MG node counts does not
improve the fit in LPTL (all readings) and that each Figure 4 claim holds in part (91% to 98%). The one
region result that supports the paper's main conclusion, the MG effect in LATL, holds in 3.5% of readings.

What the reader's answer changed. No outcome changes, because the adopted reading is still (a), word
frequency and breaks not orthogonal to Word Rate. With every other point at its first reading, reading (b)
would change seven:

| Claim | Adopted, reading (a) | Reading (b) |
|---|---|---|
| fig4-mg-node-counts-four-rois | Partially reproduced | Reproduced |
| table1-latl-markov | Not reproduced | Reproduced |
| table1-latl-mg | Reproduced | Not reproduced |
| table1-lifg-markov | Partially reproduced | Not reproduced |
| table1-lptl-cfg | Not reproduced | Partially reproduced |
| table1-mg-absent-outside-left-temporal | Reproduced | Not reproduced |
| fig5-word-rate-localizer | Not reproduced | Reproduced |

'''+s[j:]
i=s.index('A point about the paper.')
s=s[:i]+'''A point about the paper. Its correlation of -0.54 between CFG surprisal and word frequency is matched
here when frequency is made orthogonal to Word Rate (-0.52), and not when it is left as it is (-0.08) or
only centred over words (-0.44). The text describes the step for the syntactic predictors and is silent on
frequency and breaks. The paper's wording speaks for reading (a) and this number for reading (b), so the
question is for the authors. Under (b) the paper's Word Rate map is reproduced, and the MG effect in LATL is not.
'''
put('c99',s)
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')
p='entries/brennan-2016/README.md'; s=open(p).read()
rr("gives the share that supports each outcome.","gives the share that supports each outcome. A reader's answer made one of these details a full reading:\nwhether word frequency and prosodic breaks were made orthogonal to Word Rate. The outcomes above take them\nas not orthogonal. If they were, seven outcomes would differ, among them the Word Rate map (reproduced)\nand the Minimalist Grammar effect in LATL (not reproduced); the notebook's summary lists them.")
open(p,'w').write(s)
E
cp attempts/brennan-2016-01.yaml $TMPDIR/orig.yaml
python3 - <<'E'
import yaml
raw=open('attempts/brennan-2016-01.yaml').read()
for w in (100,103,105,107,110): print(w, yaml.safe_dump(yaml.safe_load(raw),sort_keys=False,allow_unicode=True,width=w)==raw)
E
tail -c 50 $TMPDIR/orig.ipynb | od -c | tail -3; git diff --stat -- entries/brennan-2016/reproduce_brennan_2016.ipynb
```

```
100 True
103 False
105 False
107 False
110 False
0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
 entries/brennan-2016/reproduce_brennan_2016.ipynb | 143 ++++++++++++++--------
 1 file changed, 89 insertions(+), 54 deletions(-)
```

**Agent calls Bash**

```bash
sed -i 's/width=105/width=100/g; s/and 3gram.p and cfg.td, which the paper does not find, do\./and 3gram.p and cfg.td, which the paper does not find, do in order (a)./' $TMPDIR/text.py
cat >> $TMPDIR/text.py <<'E'
nb=json.load(open(nbp)); C={c['id']:c for c in nb['cells']}
put('c100','''# Every outcome under the two readings of the control predictors, all else at its first reading (order (a)).
first, second = {**A.judge(M), **W[main][1]}, {**A.judge(Mb), **W[orth][1]}
for c in first:
    if " (" not in c:
        print(f"{c:42s} (a) {first[c]:22s} (b) {second[c]:22s}", "differs" if first[c] != second[c] else "")
'''+src('c100'))
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')
E
python3 $TMPDIR/text.py && git diff attempts | grep '^-' | head -5
grep -nP "—|–|\brather\b" attempts/brennan-2016-01.yaml entries/brennan-2016/README.md entries/brennan-2016/alice.py entries/brennan-2016/*.ipynb | head
date -u; python3 tools/entry.py lock entries/brennan-2016 2>&1 | tail -5; git diff --stat; python3 tools/entry.py all entries/brennan-2016 2>&1 | tail -15; date -u
```

```
--- a/attempts/brennan-2016-01.yaml
-  notes: In the main reading LATL (21 against 23) and RATL (21 against 22) are within 10%, and LIFG (16
-    against 21), LPTL (16 against 24), LIPL (15 against 24) and LPreM (11 against 24) are below. There
-    are 23 participants here and 26 in the paper. No reading of LIFG, LPTL, LIPL or LPreM comes within
-    10%; the most found are 16, 21, 20 and 16. The authors picked peaks by eye, and their coordinates
Thu Dec 31 05:05:04 UTC 2026
wrote brennan-2016/requirements.lock.txt (Python 3.13, with hashes)
 attempts/brennan-2016-01.yaml                     | 455 +++++++++++++++-------
 entries/brennan-2016/README.md                    |   5 +-
 entries/brennan-2016/alice.py                     |  56 ++-
 entries/brennan-2016/reproduce_brennan_2016.ipynb | 236 +++++++----
 4 files changed, 493 insertions(+), 259 deletions(-)
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
0 error(s)
pass  reproduce_brennan_2016.ipynb  (355 s)
Thu Dec 31 05:11:15 UTC 2026
[This command modified 1 file you've previously read: attempts/brennan-2016-01.yaml. Call Read before editing.]
```

**Agent calls Bash**

```bash
python3 tools/entry.py handover entries/brennan-2016 2>&1 | tail -4 &
python3 - <<'E'
import json,os,re,base64
T=os.environ.get('TMPDIR')
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))
ex={c['id']:''.join(''.join(o['text']) for o in c.get('outputs',[]) if o['output_type']=='stream') for c in nb['cells'] if c['cell_type']=='code'}
old={}
for f in('roi','wb'):
    for m in re.finditer(r'##### (c\d+)\n(.*?)\n?\[\1 [\d.]+s\]',open(f'{T}/{f}.txt').read(),re.S): old[m[1]]=m[2]
def num(s): return re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',s)
norm=lambda s:[l for l in re.sub(r'\n+','\n',s).strip().split('\n') if not l.startswith(('Reading (','Variants'))]
for k,v in old.items():
    a,b=norm(v),norm(ex[k]); print(k,"same" if a==b else [x for x in zip(a,b) if x[0]!=x[1]][:2])
print(ex['c26']); print(ex['c39'][:700]); print(ex['c100']); print(ex['c13'][-250:])
print([o for c in nb['cells'] for o in c.get('outputs',[]) if o.get('name')=='stderr' or o['output_type']=='error'])
for i in('c27','c77'):
    for c in nb['cells']:
        if c['id']==i:
            for o in c['outputs']:
                if 'image/png' in o.get('data',{}): open(f'{T}/{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
E
wait; ls -la executed/brennan-2016/handover; git status --short | grep -v '^??'; echo $TMPDIR; date -u
```

**Agent calls Bash**

```bash
git diff -U0 attempts | grep '^[-+]  outcome\|^[-+]  assumed\|^[-+]  measured'; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/brennan-2016-01.yaml'))
for o in r['outcomes']: print(o['claim'],o['outcome'],o.get('assumed'))
for c in('fig5-word-rate-localizer','predictor-correlations','whole-brain-frequency-lifg'):
    o=[x for x in r['outcomes'] if x['claim']==c][0]; print(o['notes'],o['deviations'][-2:])
E
```

```
c20 same
c23 same
c26 same
c27 same
c30 same
c33 same
c36 same
c39 same
c43 same
c46 same
c49 same
c52 same
c55 same
c58 same
c61 same
c64 same
c67 same
c70 same
c73 same
c76 same
[... 66 more lines not kept]
```

```
quiz-scores-above-chance reproduced None
table1-roi-timecourse-counts partially_reproduced True
predictor-correlations partially_reproduced None
fig4-cfg-surprisal-all-rois partially_reproduced True
fig4-pos-ngrams-four-rois partially_reproduced True
fig4-cfg-node-counts-latl-lptl partially_reproduced True
fig4-mg-node-counts-four-rois partially_reproduced True
table1-latl-markov not_reproduced True
table1-latl-cfg partially_reproduced True
table1-latl-mg reproduced True
table1-ratl-pos-bigram-cfg-surprisal not_reproduced True
table1-lifg-markov partially_reproduced True
table1-lifg-no-hierarchical not_reproduced True
table1-lptl-markov partially_reproduced True
table1-lptl-cfg not_reproduced True
table1-lptl-mg not_reproduced None
table1-lipl-lprem-cfg-surprisal-only not_reproduced True
table1-mg-absent-outside-left-temporal reproduced True
fig5-word-rate-localizer not_reproduced True
fig5-pos-bigram-posterior-temporal reproduced None
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c77.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 tools/entry.py check entries/brennan-2016 | tail -2; python3 tools/entry.py run entries/brennan-2016 | tail -2; git status --short | grep -v '^??'
```

```
0 error(s)
pass  reproduce_brennan_2016.ipynb  (355 s, reused)
reused the executed copies of 2026-12-31 05:11 UTC: nothing the run reads has changed since (hash 36ba621e8ccf). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/brennan-2016-01.yaml
 M entries/brennan-2016/README.md
 M entries/brennan-2016/alice.py
 M entries/brennan-2016/reproduce_brennan_2016.ipynb
```

**Agent**

No outcome changed after the reader's answers, but seven now depend visibly on one choice the paper leaves open. The entry is locked, its check gives 0 errors, and the notebook ran clean in 355 s. The handover is built, and nothing is committed or pushed.

## The questions and what the answers changed

All three questions made the same point. The claims file said "only" the syntactic predictors were made orthogonal to Word Rate, and the paper does not say "only". The reader agreed and amended the criterion, so word frequency and prosodic breaks now have two readings:
- **(a)** not orthogonal to Word Rate, which the criterion says the paper's wording favours;
- **(b)** both orthogonal to Word Rate.

| Question | What the answer changed | Earlier outcome | Outcome now |
|---|---|---|---|
| `predictor-correlations` | The r of -0.517 (paper -0.54) now counts under (b). The best combination matches 5 of 6 values, up from 4. `cfg.surp` with `3gram.p` stays at 0.384 against 0.45. | partial | partial |
| `table1-roi-timecourse-counts` | (b) is now run with every anatomical rule. Counts are 21, 17, 12, 19, 19, 20 under (b), against 21, 21, 16, 16, 15, 11 under (a). No set of rules gets more than 2 of 6 within tolerance. | partial | partial |
| `fig5-word-rate-localizer` | The choice is now a listed open point. Under (a) no positive cluster survives correction at the main settings. Under (b) five do, all on the left. | not reproduced | not reproduced (assumed) |

## Other claims built on the same predictors

I re-ran the other 21 claims that use these predictors under both readings; only `quiz-scores-above-chance` is unaffected. All 21 keep their earlier outcome under (a). With every other open point at its first reading, (b) would change six of them, plus the Word Rate map:

| Claim | Earlier outcome | Outcome now, (a) | Under (b) |
|---|---|---|---|
| `fig4-mg-node-counts-four-rois` | partial | partial | reproduced |
| `table1-latl-markov` | not reproduced | not reproduced | reproduced |
| `table1-latl-mg` | reproduced | reproduced | not reproduced |
| `table1-lifg-markov` | partial | partial | not reproduced |
| `table1-lptl-cfg` | not reproduced | not reproduced | partial |
| `table1-mg-absent-outside-left-temporal` | reproduced | reproduced | not reproduced |
| `fig5-word-rate-localizer` | not reproduced | not reproduced | reproduced |

These 15 have the same outcome under both readings:
- **Reproduced:** `fig5-pos-bigram-posterior-temporal`, `fig5-pos-bigram-fusiform`, `whole-brain-frequency-lifg`.
- **Partial:** `fig4-cfg-surprisal-all-rois`, `fig4-pos-ngrams-four-rois`, `fig4-cfg-node-counts-latl-lptl`, `table1-latl-cfg`, `table1-lptl-markov`.
- **Not reproduced:** `table1-ratl-pos-bigram-cfg-surprisal`, `table1-lifg-no-hierarchical`, `table1-lptl-mg`, `table1-lipl-lprem-cfg-surprisal-only`, `whole-brain-no-cfg-mg-effects`, `fig5-cfg-surprisal-uncorrected-trends`, `whole-brain-mg-no-clusters-liberal`.

The totals are unchanged: 7 reproduced, 8 partial, 10 not reproduced, none blocked.

## For the verifier to weigh

- **Why I kept (a):** it was the main reading before any outcome was seen, and switching now would be choosing with the results in view. It is recorded as an assumption wherever (b) gives a different outcome.
- **The evidence is split:** the paper's wording favours (a), but its own r of -0.54 favours (b). Merely centring word frequency gives only -0.44. The record puts this question to the paper's authors.
- **The paper's main conclusion stays weakly supported:** the Minimalist Grammar effect in LATL holds in 3.5% of all joint readings, and not under (b) at the main settings.

I also updated the README, the helper `alice.py`, three findings in the record and the notes of every re-run claim.

## End of run

29 turns, 17 minutes, $3.02 at API prices, result: success.
