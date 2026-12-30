# robinson-2025 · author-revise-1 · run 52615991803

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/robinson-2025 transcripts/robinson-2025 questions paper | head -100
```

**Agent calls Bash**

```bash
cat transcripts/robinson-2025/verifier-1-report.md; git diff | head -50
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/blnvuxdy8.txt

Preview (first 2KB):
Tue Dec 29 21:38:02 UTC 2026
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
## A. Outcomes

I count 49 claims in the claims file: 39 reproduced, 10 partially reproduced, 0 not reproduced and 0 blocked. "Draw 0" is the draw the notebook says decides. "Halves a/b" are the two split-half readings in M6. Where readings of equal standing disagree at draw 0, I give "partially_reproduced" unless I say otherwise.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | Cell 16: 53.48% at 78 ms against 51.81% at 99 ms, all within limits. All 5 draws agree. |
| fig2b-single-right-hemisphere | reproduced | Cell 18: 55.11% at 78 ms against 52.55% at 104 ms. The 104 ms onset sits exactly on the limit; draw 3 is partial. |
| table1-single-peak-times | reproduced | Cell 20: 212 against 244 ms, and 154 against 249 ms, all within limits. Draw 1 is partial. |
| fig2-fig3-ipsilateral-above-chance | reproduced | Cell 22: all four combinations have sustained BF>10 in every draw. |
| fig2c-single-right-stronger-contra | reproduced | Cell 24: runs of 22 and 29 ms. Both rules hold in all draws. |
| fig2c-single-right-stronger-ipsi | reproduced (fragile) | Cell 26: rule a fails. Rule b, which the criterion adopts, passes with 31 points at BF>3. Draw 2 has none. |
| figs6-nonface-objects-right-stronger | reproduced | Cell 28: peaks 53.98 against 52.65%, and 51.99 against 51.43%. |
| figs7s8-faces-words-right-numerically-stronger | partially_reproduced | Cell 30: no sustained difference, but contralateral words peak lower on the right at draw 0 (51.39 against 51.56%). Three of 5 draws reproduce. |
| fig3a-dual-left-hemisphere | partially_reproduced | Cell 33: both orders hold. The ipsilateral onset (117 ms) and peak (51.03%) are outside limits. It is reproduced with all 96 word repeats (see B1). |
| fig3b-dual-right-hemisphere | reproduced | Cell 35: 54.62% at 77 ms against 51.26% at 87 ms. Draw 2 is partial. |
| table1-dual-peak-times | reproduced (fragile) | Cell 37: 115/251 and 209/257 ms, with all four orders and limits met. Draws
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md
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
sed -n 330,900p docs/protocol.md; ls -laR entries/robinson-2025 | head -60;ls -la paper questions transcripts/robinson-2025; git log --stat | head -60; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (57.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/bddvc0vbl.txt

Preview (first 2KB):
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,560p docs/protocol.md
```

```
and the next attempt's author reads it with the paper.

- A method detail a note gives is used like one taken from the paper. The
  deviation, or the notebook, cites the note's issue in place of a passage.
- Code a note links may be read like the paper's own code.
- Data a note points to outside the paper's datasets are inputs, listed under
  `inputs`.
- A note does not change a claim's statement, expected values or criterion.
- A note that says what an outcome should be is not evidence. The claim is
  tested all the same.
- The record lists every note the attempt used under
  `provenance: author_notes`, so that a reader can see that the authors'
  input went into it.

### 2. Check the data against its description

Descriptive metadata is often wrong. For every quantity the analysis uses,
check the description against the values: units and ranges, sampling rates,
counts of subjects, sessions, trials and cells, the size of an arena, which
conditions exist. Show that every data stream shares the clock of the trial
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 560,900p docs/protocol.md
```

```
on the dataset's page. A mismatch between the files and the paper is about
    the data: it is what a user of the dataset needs to know.
  - **the paper** (`about: paper`): the paper, its methods or its published
    code, with nothing wrong in the files. These are on the paper's page.

  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/robinson-2025 | head -60;ls -la paper questions claims/robinson* transcripts/robinson-2025; git log --stat | head -60; nproc; free -g; df -h . ; env | grep -i -E 'cache|data|encore' | cut -c1-150
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/bzxeixir4.txt

Preview (first 2KB):
entries/robinson-2025:
total 292
drwxr-xr-x   2 runner runner   4096 Dec 29 21:19 .
drwxr-xr-x 716 runner runner  28672 Dec 29 21:19 ..
-rw-r--r--   1 runner runner  12002 Dec 29 21:19 README.md
-rw-r--r--   1 runner runner    838 Dec 29 21:19 entry.yaml
-rw-r--r--   1 runner runner  33748 Dec 29 21:19 hemifield.py
-rw-r--r--   1 runner runner 139278 Dec 29 21:19 reproduce_robinson_2025.ipynb
-rw-r--r--   1 runner runner     36 Dec 29 21:19 requirements.in
-rw-r--r--   1 runner runner  58250 Dec 29 21:19 requirements.lock.txt
-rw-r--r-- 1 runner runner 72511 Dec 29 21:19 claims/robinson-2025.yaml

paper:
total 5556
drwxr-xr-x  2 runner runner    4096 Dec 29 21:37 .
drwxr-xr-x 21 runner runner    4096 Dec 29 21:38 ..
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/robinson-2025 questions/robinson* attempts/robinson* ; ls -la executed/ executed/robinson-2025 2>&1 | head -30; git log --stat -3| head -30; nproc; free -g; df -h . ; cat entries/robinson-2025/README.md entries/robinson-2025/entry.yaml entries/robinson-2025/requirements.in; git status --short; which python uv; cat docs/agents/*revise* | head -80
```

**Agent calls Read**

```json
{
 "file_path": "entries/robinson-2025/hemifield.py"
}
```

```
1	"""Loading and measures for OpenNeuro ds005087 (snapshot 1.0.1), rapid lateralised object EEG.
2	
3	Where the parameters come from
4	------------------------------
5	Paper: Robinson et al. (2025), doi:10.1126/sciadv.adq0889. Code: github.com/amandakrobinson/hemifield-eeg
6	at commit bf4b5d6c71af2fc26306ce53baacc595896ba971. M1 to M7 are the shared methods in the header of
7	claims/robinson-2025.yaml, which cite both.
8	
9	* Continuous data. derivatives/eeglab/*.set in the dataset is the file run_preprocessing.m writes after
10	  interpolation, average reference and the two filters, and the file it starts from when it exists.
11	* CSD. Weights from the deposited derivatives/CSD_montage.mat (G, H), smoothing 1e-5 and unit head radius,
12	  the defaults of the CSD toolbox that run_preprocessing.m leaves in place (M1).
13	* Epochs of -100 to 799 ms (Methods, EEG recording and preprocessing; pop_epoch excludes the last sample).
14	* Clusters. Methods, Neural decoding; larger and frontal ones from the claims file (supplement).
15	* LDA. cosmo_classify_lda of CoSMoMVPA with its default shrinkage of 0.01 times the mean variance (M2).
16	  Centring the features ('demean', M6) cannot change an LDA prediction, so there is no switch for it.
17	* Balancing. For each pair and fold the larger class of the training set is subsampled at random without
18	  replacement to the size of the smaller one; the test set is left as it is (run_decoding.m, M2).
19	* Bayes factor. R BayesFactor ttestBF, rscale 0.707, complement of the null interval against the point
20	  null (bayesfactor_R_wrapper.m, returnindex 2, M3), computed here by quadrature.
[... 711 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c attempts/robinson-2025-01.yaml; sed -n 1,330p attempts/robinson-2025-01.yaml
```

```
68635 attempts/robinson-2025-01.yaml
schema_version: 3
id: robinson-2025-01
datasets:
- archive: openneuro
  id: ds005087
  version: 1.0.1
  doi: 10.18112/openneuro.ds005087.v1.0.1
  relation: primary
paper: doi:10.1126/sciadv.adq0889
date: 2026-12-29
entry: robinson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 311 more lines not kept]
```

```
ls: cannot access 'questions/robinson*': No such file or directory
-rw-r--r-- 1 runner runner 68635 Dec 29 21:19 attempts/robinson-2025-01.yaml

transcripts/robinson-2025:
total 452
drwxr-xr-x   2 runner runner   4096 Dec 29 21:19 .
drwxr-xr-x 684 runner runner  20480 Dec 29 21:19 ..
-rw-r--r--   1 runner runner   8273 Dec 29 21:19 author-report.md
-rw-r--r--   1 runner runner 230716 Dec 29 21:19 author.md
-rw-r--r--   1 runner runner   2403 Dec 29 21:19 claims-check-report.md
-rw-r--r--   1 runner runner  39247 Dec 29 21:19 claims-check.md
-rw-r--r--   1 runner runner   3556 Dec 29 21:19 claims-report.md
-rw-r--r--   1 runner runner  89749 Dec 29 21:19 claims.md
-rw-r--r--   1 runner runner  13281 Dec 29 21:19 verifier-1-report.md
-rw-r--r--   1 runner runner  33001 Dec 29 21:19 verifier-1.md
executed/:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 29 21:37 .
drwxr-xr-x 21 runner runner 4096 Dec 29 21:38 ..
drwxr-xr-x  3 runner runner 4096 Dec 29 20:59 robinson-2025
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,620p attempts/robinson-2025-01.yaml | grep -v -E "^  - Decoding starts from the authors|^    as run_preprocessing.m does when|^    The notebook compares 40 s"
```

```
output: claim:fig4-interference-after-150ms
  seed_sensitive: true
  notes: The difference starts at 230 ms for contralateral and 225 ms for ipsilateral stimuli. Before
    150 ms BF > 3 is met at 148 and 149 ms (0.76 and 0.77 points) and, with the opposite sign, 44 ms for
    contralateral stimuli, and at 123 and 137 to 139 ms for ipsilateral ones. The contralateral onset
    is close to the limit. In draws 1 to 4 it is 145, 147, 148 and 141 ms, a partial result, while the
    ipsilateral onset stays at 189 to 225 ms.
  deviations:
  - The 48 of 96 repeats of each word are drawn at random over all sequences, once per participant, condition
    and hemifield (Methods, Stimuli and design, "only 48 repeats for the word stimuli were analyzed, randomly
    selected"). All claims on the full decoding share the draw, whose seed is that of fig2a-single-left-hemisphere.
- claim: fig4-interference-more-robust-ipsi
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:fig4-interference-more-robust-ipsi
  notes: Ipsilateral stimuli have more points with BF > 10 (101 against 38), more with BF > 3 (157 against
    66) and a longer run of BF > 10 (33 against 20 ms), so all three readings agree, as they do in all
    five draws. The largest mean differences are equal (1.17 points), and the largest BF is higher for
    contralateral stimuli (2810 against 435).
  deviations:
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,1100p attempts/robinson-2025-01.yaml | grep -v -E "^  - Decoding starts from the authors|^    as run_preprocessing.m does when|^    The notebook compares 40 s"
```

```
notebook: reproduce_robinson_2025.ipynb
  output: claim:fig8b-contra-reflects-behavior
  notes: Contralateral correlations are positive and sustained for both tasks, with longest runs of BF
    > 10 of 331 ms (image) and 239 ms (concept) from 88 ms, and peaks of 0.112 at 131 ms and 0.057 at
    136 ms. All 20 participants have positive mean correlations at 100 to 300 ms for both tasks. All draws,
    both readings of the halves and the RDMs of the 12-fold decoding agree.
  deviations:
  - Split halves use a draw of 48 word repeats with the seed of fig5b-shared-representations (plus 1 for
    the second reading of the halves), shared by all claims on split halves.
  - The triplet data come from the paper's GitHub repository, as OSF 9us3y holds the stimuli and the preprint
    only (claims file, header).
- claim: fig8b-ipsi-reflects-behavior
  outcome: reproduced
  notebook: reproduce_robinson_2025.ipynb
  output: claim:fig8b-ipsi-reflects-behavior
  assumed: true
  notes: Ipsilateral correlations are sustained for the image task (36 ms from 256 ms) and the concept
    task (longest run 35 ms), with peaks of 0.044 and 0.029, below the contralateral 0.112 and 0.057;
    the fall is larger for the image task (0.068 against 0.028). All five draws agree. With the code's
    halves the concept task has no sustained run (longest 6 ms) and passes the pointwise rule only, a
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/robinson-2025.yaml
```

```
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
# split-half decoding, statistics, RSA and plotting code in MATLAB, the behavioral triplet data and derived
# results. The files under results/ come from the dataset and were NOT opened. The code predates the
# published revision. It has nothing for the delay analysis of the final Figure 5D, for the commonality
# analysis of Figure 8C, for the larger and frontal clusters of Figures S3 to S5, or for the comparison of
[... 120 more lines not kept]
```

**Agent**

The record and the helper are read. Next come the split-half and commonality criteria, then the notebook.

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/robinson-2025.yaml'))
ids="figs7s8-faces-words-right-numerically-stronger fig2c-single-right-stronger-ipsi fig3a-dual-left-hemisphere fig4-interference-after-150ms table1-onsets-contra-before-ipsi fig5b-highest-correlations-contra-earlier fig5c-contra-times-earlier fig5d-single-delay-asymmetry fig5d-dual-no-asymmetry figs10-objects-only-asymmetry figs11-asymmetry-each-hemifield fig8b-ipsi-reflects-behavior fig8b-ipsi-tasks-similar fig8b-ipsi-concept-more-reliable figs13-image-task-right-advantage fig8c-image-unique-both fig8c-concept-unique-contra-only fig8c-common-variance-both fig8c-common-share-larger-ipsi figs5-frontal-minimal-decoding figs3s4-larger-clusters figs12-consistency-each-hemifield".split()
for c in d['claims']:
    if c['id'] in ids: print('##',c['id'],'\nS:',c['statement'],'\nQ:',c.get('quote'),c.get('inferred'),'\nE:',c.get('expected'),'\nC:',c.get('criterion'),'\ndep',c.get('depends_on'),'\n')
print(yaml.dump(d.get('checks'))[:3000])
E
```

```
## fig2c-single-right-stronger-ipsi 
S: With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than over the left. 
Q: Representations in the right hemisphere were stronger than those in the left hemisphere for both contralateral and ipsilateral stimuli None 
E: None 
C: As in stats_decoding_peripheral.m, per participant and time point the accuracy of the right cluster for RVF stimuli minus that of the left cluster for LVF stimuli, with the Bayes factor for a nonzero difference (M1 to M3, header). Reproduced when the difference is positive and reliable under the rules of M5, both of which are run; if they differ, rule (b) is adopted, as the paper's plot shows no run of 10 time points with BF > 10 (M5, exception). The legend of Figure 2 names this result for contralateral stimuli only, which is noted with the outcome. 
dep None 

## figs7s8-faces-words-right-numerically-stronger 
S: For faces alone and for words alone, decoding is numerically stronger over the right than the left hemisphere, but not reliably so. 
Q: For faces and words separately, decoding was also numerically stronger in the right hemisphere than the left hemisphere, but this was not statistically reliable None 
E: None 
C: Single peripheral condition, decoding as in M1 and M2 (header), averaged over pairs of the 4 faces, and over pairs of the 12 words (stats_decoding_peripheral_perobject.m). The test is the Bayes factor of the right minus left difference (M3), for contralateral and for ipsilateral stimuli. The absence is judged by the sustained rule of M5. Reproduced when no such difference is sustained for faces or for words and the peak group mean accuracy for contralateral stimuli is higher over the right cluster for both; partially reproduced when no difference is sustained but the numerical order fails for one class. Not reproduced when a sustained difference is found. The peaks for ipsilateral stimuli are reported. 
dep None 

## fig3a-dual-left-hemis
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))
out=[]
for i,c in enumerate(n['cells']):
    s=f"\n===== {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source'])
    for o in c.get('outputs',[]):
        if 'text' in o: s+="\n--- OUT\n"+''.join(o['text'])
        elif 'data' in o: s+="\n--- DATA "+str(list(o['data']))+("" if 'image/png' in o['data'] else ''.join(o['data'].get('text/plain','')))
    out.append(s)
import os
p=os.environ['TMPDIR']+'/nb.txt'; open(p,'w').write('\n'.join(out)); print(p,len(''.join(out)))
E
cat executed/robinson-2025/.clean-run.json executed/robinson-2025/result.json; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (47.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/bw9e5k9pf.txt

Preview (first 2KB):
/tmp/claude-1001/nb.txt 311455
{
 "entry": "robinson-2025",
 "hash": "f98af1b044b98c8d29d43d4d4e48c1da5711c4051de516ffd902e82e9d9b29db",
 "finished": 1798577961,
 "results": [
  {
   "notebook": "reproduce_robinson_2025.ipynb",
   "ok": true,
   "seconds": 2014,
   "sha256": "ec7a1896af140479218465db8c629cab3cd73f1aa79e07a3b9db1eae1ab22101"
  }
 ]
}
{
 "entry": "robinson-2025",
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 560
}
```

```
1	
2	===== 0 markdown  id=c000
3	# Reproducing Robinson et al. (2025) from OpenNeuro ds005087
4	
5	Paper. Robinson AK, Grootswagers T, Shatek SM, Behrmann M, Carlson TA (2025). Dynamics of visual object coding within and across the hemispheres: Objects in the periphery. Science Advances 11, eadq0889. [doi:10.1126/sciadv.adq0889](https://doi.org/10.1126/sciadv.adq0889). The claims were written from the version of record (PMC11691691) and its supplement.
6	
7	Dataset. [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005087.v1.0.1](https://doi.org/10.18112/openneuro.ds005087.v1.0.1). The paper cites the dataset without a version. Snapshot 1.0.1 (2025-01-23) is the most recent one, and its change log gives only updated publication details over 1.0.0. The next cell prints the checksum of each file read.
8	
9	What is used. The raw recordings are 63 channels against Cz at 1000 Hz. The dataset also holds the authors' continuous data after interpolation, average reference and filtering (`derivatives/eeglab`), and the matrices of their current source density transform (`derivatives/CSD_montage.mat`). The authors' script starts from these files when they exist, and so does this notebook; it compares each with its raw recording. The triplet judgments of Figures 7 and 8 are not in the dataset and come from the paper's repository, [amandakrobinson/hemifield-eeg](https://github.com/amandakrobinson/hemifield-eeg) at commit `bf4b5d6`. Its derived EEG results were not opened.
10	
11	Random draws. Every result with a random part is computed under the claim's seed (draw 0) and that seed plus 1000, 2000, 3000 and 4000 (draws 1 to 4). Draw 0 decides the outcome.
12	
13	Claims. All 49 are tested and none is blocked.
14	
15	| Claim | Tested | Uses |
16	|---|---|---|
17	| `fig2a-single-left-hemisphere` | yes | dataset |
18	| `fig2b-single-right-hemisphere` | yes | dataset |
19	| `table1-single-peak-times` | yes | dataset
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 560,
 "limit": 560
}
```

```
560	    e = H.effect(ACC[0][:, c, vc, h] - ACC[0][:, c, vi, h])
561	    show(e, "contra minus ipsi, draw 0")
562	    x = ACC[0][:, c, vc, h].max(1) - ACC[0][:, c, vi, h].max(1)
563	    print("participants whose contralateral peak is the higher:", int((x > 0).sum()), "of 20")
564	    return outcomes(f)
565	
566	def show(e, name):
567	    print(f"{name}: BF>10 at {e['n10']} and BF>3 at {e['n3']} of 799 points in the stated direction, first BF>3 at {e['first3']} ms, "
568	          f"runs of 10 or more with BF>10 {e['runs10'][:6]}, longest {e['longest']}; BF<1/3 at {e['nnull']}; "
569	          f"largest mean difference {e['maxdiff']:.4f} at {e['at']} ms, largest BF {e['maxbf']:.3g}")
570	
571	def judged(e, prefer=None):
572	    """Both rules of M5; they agree, or the preferred one decides."""
573	    if e["sustained"] == e["pointwise"]:
574	        return "reproduced" if e["sustained"] else "not"
575	    return "reproduced" if e["pointwise" if prefer == "b" else "sustained"] else "not"
576	
577	def test_effect(make, prefer=None, name="difference", decide=True):
578	    es = [H.effect(make(ACC[d])) for d in range(H.DRAWS)]
579	    for d, e in enumerate(es): show(e, f"{name}, draw {d}")
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1120,
 "limit": 420
}
```

```
1120	===== 64 code ['claim:fig4-dual-weaker-ipsi'] id=c064
1121	OUT["4i"], E4I = test_effect(lambda A: interference(A, IPS), name="single minus dual, ipsi")
1122	--- OUT
1123	single minus dual, ipsi, draw 0: BF>10 at 101 and BF>3 at 157 of 799 points in the stated direction, first BF>3 at 123 ms, runs of 10 or more with BF>10 [(225, 11), (238, 13), (255, 33)], longest 33; BF<1/3 at 517; largest mean difference 0.0117 at 241 ms, largest BF 435
1124	single minus dual, ipsi, draw 1: BF>10 at 153 and BF>3 at 207 of 799 points in the stated direction, first BF>3 at 122 ms, runs of 10 or more with BF>10 [(199, 55), (255, 48), (315, 16), (333, 10)], longest 55; BF<1/3 at 453; largest mean difference 0.0123 at 261 ms, largest BF 1.47e+04
1125	single minus dual, ipsi, draw 2: BF>10 at 189 and BF>3 at 271 of 799 points in the stated direction, first BF>3 at 122 ms, runs of 10 or more with BF>10 [(189, 137)], longest 137; BF<1/3 at 385; largest mean difference 0.0131 at 260 ms, largest BF 2.33e+06
1126	single minus dual, ipsi, draw 3: BF>10 at 195 and BF>3 at 265 of 799 points in the stated direction, first BF>3 at 69 ms, runs of 10 or more with BF>10 [(192, 122), (315, 28)], longest 122; BF<1/3 at 352; largest mean difference 0.0130 at 261 ms, largest BF 2.87e+04
1127	single minus dual, ipsi, draw 4: BF>10 at 151 and BF>3 at 212 of 799 points in the stated direction, first BF>3 at 114 ms, runs of 10 or more with BF>10 [(191, 21), (218, 98), (358, 11)], longest 98; BF<1/3 at 456; largest mean difference 0.0139 at 261 ms, largest BF 7.97e+03
1128	single minus dual, ipsi, even draw: BF>10 at 193 and BF>3 at 259 of 799 points in the stated direction, first BF>3 at 113 ms, runs of 10 or more with BF>10 [(193, 151), (389, 12)], longest 151; BF<1/3 at 403; largest mean difference 0.0140 at 309 ms, largest BF 9.46e+03
1129	single minus dual, ipsi, all 96 word repeats: BF>10 at 163 and BF>3 at 216 of 799 points in the stated direction, first BF>3 at 122 ms, runs of 10 or more with BF>
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1540
}
```

```
File content (304.3KB) exceeds maximum allowed size (256KB). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file. To read it anyway, up to what still fits in your context, call Read again with allow_large: true — only if you genuinely need all of it or the user asked for the whole file.
```

**Agent calls Bash**

```bash
date -u; wc -l $TMPDIR/nb.txt; sed -n 1540,1760p $TMPDIR/nb.txt | cut -c1-900
```

```
Tue Dec 29 21:38:47 UTC 2026
3063 /tmp/claude-1001/nb.txt
halves b, draw 2, all, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0021 at 20 ms, largest BF 1.23; participants positive at 14 to 38 ms 13 of 20
halves b, draw 3, all, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0027 at 74 ms, largest BF 0.414; participants positive at 14 to 38 ms 12 of 20
halves b, draw 3, all, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0027 at 74 ms, largest BF 0.486; participants positive at 14 to 38 ms 12 of 20
halves b, draw 4, all, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0020 at 31 ms, largest BF 0.456; participants positive at 14 to 38 ms 15 of 20
halves b, draw 4, all, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0012 at 31 ms, largest BF 0.048; participants positive at 14 to 38 ms 12 of 20
outcomes, halves by sequence number (a): [('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not')]
outcomes, halves by presentation order (b): [('partial', 'not'), ('partial', 'partial'), ('not', 'not'), ('not', 'not'), ('not', 'not')]
variant, all 96 repeats of each word:
halves a, draw all 96, all, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0023 at 42 ms, largest BF 0.522; participants positive at 14 to 38 ms 12 of 20
halves a, draw all 96, all, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0020 at 30 ms, largest BF 0.41; participants positive at 14 to 38 ms 11 of 20
halves b, draw all 96, all, single, scope a: BF>10 at 26 delays, runs [(13, 3), (17, 23)]; BF>3 at 30; largest difference 0.0043 at 31 ms, largest BF 3.76e+03; participants positive at 14 to 38 ms 18 of 20
halves b, draw all 96, all, single, scope b: BF>10 at 18 delays, runs [(18, 18)]; BF>3 at 25; largest difference 0.0036 at 31 ms, largest BF 385; participants positive at 14 to 3
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1760,2010p $TMPDIR/nb.txt | cut -c1-1100
```

```
> there were higher correlations within the contralateral hemisphere than the shared (“across”) hemisphere correlations

Results, Consistency within and across hemispheres; Figure 6

===== 105 code ['claim:fig6-contra-within-above-across'] id=c105
def f6c(r, d):
    e = H.effect(within_across(r, d, "contra")); show(e, f"halves {r} draw {d} within contra minus across")
    return ("reproduced" if e["sustained"] else "not", "reproduced" if e["pointwise"] else "not")
OUT["6c"] = both_readings(f6c)
q = RSA["a", 0]; print("peak mean consistency: contra %.4f, ipsi %.4f, across %.4f" % tuple(q[k][0].mean((0, 1)).max() for k in ("contra", "ipsi", "across")))
x = within_across("a", 0, "contra")[:, IW].mean(1); print("participants with contra above across at 100 to 300 ms:", int((x > 0).sum()), "of 20")
--- OUT
halves a draw 0 within contra minus across: BF>10 at 109 and BF>3 at 154 of 799 points in the stated direction, first BF>3 at 92 ms, runs of 10 or more with BF>10 [(135, 18), (191, 18), (211, 23)], longest 23; BF<1/3 at 537; largest mean difference 0.0915 at 148 ms, largest BF 1.04e+03
halves a draw 1 within contra minus across: BF>10 at 95 and BF>3 at 157 of 799 points in the stated direction, first BF>3 at 88 ms, runs of 10 or more with BF>10 [(219, 22)], longest 22; BF<1/3 at 524; largest mean difference 0.0903 at 151 ms, largest BF 574
halves a draw 2 within contra minus across: BF>10 at 86 and BF>3 at 160 of 799 points in the stated direction, first BF>3 at 89 ms, runs of 10 or more with BF>10 [(197, 12)], longest 12; BF<1/3 at 533; largest mean difference 0.0893 at 148 ms, largest BF 173
halves a draw 3 within contra minus across: BF>10 at 142 and BF>3 at 172 of 799 points in the stated direction, first BF>3 at 93 ms, runs of 10 or more with BF>10 [(116, 25), (158, 17), (183, 26), (212, 28), (241, 10)], longest 28; BF<1/3 at 553; largest mean difference 0.0966 at 148 ms, largest BF 786
halves a draw 4 within contra minus across: BF>10 at 130 and BF>3 at 184 of 79
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2010,2400p $TMPDIR/nb.txt | cut -c1-1300
```

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/bhszx3mwv.txt

Preview (first 2KB):
image task with concept task 0.612 (paper 0.61), p 6.2e-66; within tolerance True


===== 123 markdown  id=c123
**Result: reproduced.** The two behavioral RDMs correlate at 0.612 (p = 6.2e-66).

===== 124 markdown  id=c124
### `fig7-task-model-asymmetry`

Claim. The image model fits the image task better than the concept task, and the concept model fits the concept task better than the image task.

> the image model had a higher correlation with the image similarity task than the concept similarity task ( z = 20.96, P < 0.001), and the concept model had a lower correlation with behavior on the image task than the concept task ( z = −9.68, P < 0.001)

Results, Behavioral relevance of neural representations, paragraph 2; Figure 7, C and D

===== 125 code ['claim:fig7-task-model-asymmetry'] id=c125
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2050,2230p $TMPDIR/nb.txt | cut -c1-1000 | grep -v -E "^draw [1-4]|^halves [ab] draw [1-4]"
```

```
===== 127 markdown  id=c127
## Neural representations and behavior (Figure 8, Figure S13)

Neural RDMs come from the dataset; the behavioral RDMs are the outside input.

===== 128 code  id=c128
ZB = np.stack([H.rank_z(BEH[t][:, None])[:, 0] for t in ("image", "concept")])
def neural_behaviour(cnt, tot):
    """participant x hemifield x hemisphere x task x time, single condition; halves averaged when present"""
    out = np.zeros((20, 2, 2, 2, 900))
    for s in range(20):
        for v in range(2):
            for h in range(2):
                c, n = cnt[s, 0, v, h], tot[s, 0, v, h]
                if c.ndim == 2: c, n = c[None], n[None]
                out[s, v, h] = np.mean([ZB @ H.rank_z(c[q] / n[q][:, None]) for q in range(len(c))], 0)
    return out
NB = {(r, d): neural_behaviour(D["half_" + r][:, d], D["half_n_" + r][:, d]) for r in H.READINGS for d in range(H.DRAWS)}
NBF = neural_behaviour(D["full"][:, 0], D["full_n"][:, 0])       # variant, RDMs of the 12-fold decoding
side = lambda x, P: np.mean([x[:, v, h] for v, h in P], 0)       # participant x task x time
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2230,2560p $TMPDIR/nb.txt | cut -c1-1300 | grep -v -E "^halves [ab] draw [1-4]"
```

```
outcomes, halves by sequence number (a): [('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced')]
outcomes, halves by presentation order (b): [('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced')]
participants with image above concept at 100 to 300 ms: 18 of 20
12-fold RDMs: BF>10 at 302 and BF>3 at 364 of 799 points in the stated direction, first BF>3 at 87 ms, runs of 10 or more with BF>10 [(92, 58), (177, 52), (232, 71), (312, 22), (336, 51), (389, 22)], longest 71; BF<1/3 at 315; largest mean difference 0.1001 at 121 ms, largest BF 1.52e+05

--- OUT
variant, the code's Bayes factor of both tasks' undifferenced correlations: BF>10 at 493 and BF>3 at 525 of 799 points in the stated direction, first BF>3 at 8 ms, runs of 10 or more with BF>10 [(85, 354), (459, 14), (579, 10), (596, 25)], longest 354; BF<1/3 at 184; largest mean difference 0.0839 at 131 ms, largest BF 1.05e+08


===== 137 markdown  id=c137
**Result: reproduced.** The image minus concept difference is sustained from 93 (50 ms), 254 and 387 ms, with a largest difference of 0.063 at 121 ms, positive at 100 to 300 ms in 18 of 20 participants. All draws and both readings of the halves agree (longest run 49 to 57 ms with the adopted halves). The linked code's Bayes factor, of both tasks' undifferenced correlations, does not test the difference.

===== 138 markdown  id=c138
### `fig8b-ipsi-tasks-similar`

Claim. In the ipsilateral hemisphere the neural-behavior correlation is similar for the image and the concept task.

> In contrast, the neural-behavior relationship was similar for the image and concept tasks in the ipsilateral hemisphere

Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2560,3063p $TMPDIR/nb.txt | cut -c1-1300 | grep -v -E "^halves [ab] draw [1-4]"
```

```
<persisted-output>
Output too large (56.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a5a546f2-4c47-49eb-b1e1-9896bba681ca/tool-results/bs20907o1.txt

Preview (first 2KB):
draw 2 participant RDM, cells: contra 514 significant points (longest run 399, first 68 ms, largest 0.0773); ipsi 297 (longest 226, first 94 ms, largest 0.0178)
draw 3 group RDM, labels: contra 641 significant points (longest run 538, first 79 ms, largest 0.3407); ipsi 309 (longest 292, first 95 ms, largest 0.1430)
draw 3 group RDM, cells: contra 642 significant points (longest run 539, first 79 ms, largest 0.3407); ipsi 320 (longest 313, first 95 ms, largest 0.1430)
draw 3 participant RDM, labels: contra 612 significant points (longest run 430, first 79 ms, largest 0.0806); ipsi 292 (longest 228, first 93 ms, largest 0.0207)
draw 3 participant RDM, cells: contra 610 significant points (longest run 417, first 18 ms, largest 0.0806); ipsi 296 (longest 228, first 94 ms, largest 0.0207)
draw 4 group RDM, labels: contra 624 significant points (longest run 387, first 84 ms, largest 0.3123); ipsi 292 (longest 149, first 95 ms, largest 0.1355)
draw 4 group RDM, cells: contra 616 significant points (longest run 392, first 80 ms, largest 0.3123); ipsi 289 (longest 229, first 94 ms, largest 0.1355)
draw 4 participant RDM, labels: contra 569 significant points (longest run 392, first 22 ms, largest 0.0733); ipsi 305 (longest 151, first 90 ms, largest 0.0181)
draw 4 participant RDM, cells: contra 569 significant points (longest run 393, first 79 ms, largest 0.0733); ipsi 303 (longest 217, first 90 ms, largest 0.0181)
outcome per draw: [('reproduced', 'reproduced', 'reproduced', 'reproduced'), ('reproduced', 'reproduced', 'reproduced', 'reproduced'), ('reproduced', 'reproduced', 'reproduced', 'reproduced'), ('reproduced', 'reproduced', 'reproduced', 'reproduced'), ('reproduced', 'reproduced', 'reproduced', 'reproduced')]
variant, mean of the split-h
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2577,2790p $TMPDIR/nb.txt | cut -c1-900 | head -c 29000
```

```
===== 155 markdown  id=c155
### `fig8c-concept-unique-contra-only`

Claim. The concept task explains a small but reliable amount of unique variance in the contralateral hemisphere and none in the ipsilateral hemisphere.

> The concept model was minimally but reliably reflected in the contralateral, but not ipsilateral, neural signal

Results, Behavioral relevance of neural representations, paragraph 4; Figure 8C

===== 156 code ['claim:fig8c-concept-unique-contra-only'] id=c156
def concept_only(d):
    common_table(1, d); o = []
    for u, p in COMBOS:
        c, i = sig(d, "contra", u, p, 1)[0], sig(d, "ipsi", u, p, 1)[0]
        o.append("reproduced" if c and not i else "partial" if c and i < c else "not")
    return tuple(o)
print("combinations:", COMBOS, "; points expected by chance at P < 0.001 over", int(POST.sum()), "points:", round(POST.sum() / 1001, 1))
OUT["8c2"] = outcomes(concept_only)
print("variant, mean of the split-half RDMs"); common_table(1, "half")
--- OUT
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2790,3063p $TMPDIR/nb.txt | cut -c1-1200 | grep -v '^| `' | head -c 29500
```

```
for h in range(2):
            a, b = [onset_peak(X[:, d, c, v, h], jack=False) for v in (1 - h, h)]
            pk.append(a["acc"] > b["acc"]); on.append(a["onset"] is not None and (b["onset"] is None or a["onset"] < b["onset"]))
            print(f"draw {d} {['single', 'dual'][c]} {H.HEMIS[h]}: contra peak {a['acc']:.2f}% onset {a['onset']}; ipsi peak {b['acc']:.2f}% onset {b['onset']}")
    return "reproduced" if all(pk) and all(on) else "partial" if all(pk) else "not"
OUT["s3"] = outcomes(lambda d: trend(LG, d))
--- OUT
draw 0 single LH: contra peak 53.37% onset 80; ipsi peak 51.99% onset 137
draw 0 single RH: contra peak 55.08% onset 84; ipsi peak 52.34% onset 93
draw 0 dual LH: contra peak 53.18% onset 74; ipsi peak 51.10% onset 95
draw 0 dual RH: contra peak 54.27% onset 80; ipsi peak 51.18% onset 97
draw 1 single LH: contra peak 53.55% onset 82; ipsi peak 51.93% onset 91
draw 1 single RH: contra peak 54.98% onset 80; ipsi peak 52.43% onset 104
draw 1 dual LH: contra peak 52.95% onset 82; ipsi peak 50.94% onset 118
draw 1 dual RH: contra peak 54.35% onset 78; ipsi peak 51.11% onset 99
draw 2 single LH: contra peak 53.45% onset 81; ipsi peak 51.94% onset 93
draw 2 single RH: contra peak 54.94% onset 81; ipsi peak 52.44% onset 101
draw 2 dual LH: contra peak 53.12% onset 72; ipsi peak 51.02% onset 93
draw 2 dual RH: contra peak 54.30% onset 73; ipsi peak 51.21% onset 87
draw 3 single LH: contra peak 53.49% onset 81; ipsi peak 51.83% onset 92
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
grep -E '^\| `' $TMPDIR/nb.txt | grep -v -E "\| (dataset|triplet)" | cut -c1-330; cat transcripts/robinson-2025/author-report.md; ls attempts | head -5; grep -ln "verifications:" attempts/*.yaml | head -3; ls schema* docs | head -40
```

```
# Reproduction attempt robinson-2025-01: author's report

I reproduced 45 of the 49 claims, 2 partially, and 2 not; none were blocked. The entry, attempt record, executed copy and handover are in place. Nothing is committed or pushed, and I have not verified my own work.

## 1. Outcome per claim

A = rests on an assumption (15 claims). S = changes with the random draw (16 claims).

| Claim | Outcome | Flags |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | A |
| fig2b-single-right-hemisphere | reproduced | S |
| table1-single-peak-times | reproduced | S |
| fig2-fig3-ipsilateral-above-chance | reproduced | |
| fig2c-single-right-stronger-contra | reproduced | |
| fig2c-single-right-stronger-ipsi | reproduced | A, S |
| figs6-nonface-objects-right-stronger | reproduced | |
| figs7s8-faces-words-right-numerically-stronger | partially reproduced | S |
| fig3a-dual-left-hemisphere | partially reproduced | S |
| fig3b-dual-right-hemisphere | reproduced | S |
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^===== 178/,$p' $TMPDIR/nb.txt | grep -v '^| '; grep -n -i -E "odd or even|sixfold|split-half|split half|randomly selected|odd and even" paper/*.txt | cut -c1-2500; (which pdftotext && pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; python -c "import pypdf" ) 2>&1 | tail -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && C=bf4b5d6c71af2fc26306ce53baacc595896ba971; curl -s -m 60 "https://api.github.com/repos/amandakrobinson/hemifield-eeg/git/trees/$C?recursive=1" | python -I -c "
import json,sys
for x in json.load(sys.stdin)['tree']:
    if x['path'].endswith('.m'): print(x['path'])" | tee list.txt; while read p; do curl -s -m 60 -o "$(basename $p)" "https://raw.githubusercontent.com/amandakrobinson/hemifield-eeg/$C/$p"; done < list.txt; ls -la; cat run_half_decoding.m
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('claims/robinson-2025.yaml'))
for c in d['claims']:
    if c['id'] in("fig8b-contra-reflects-behavior","fig8b-contra-image-above-concept","figs14-right-handers-same","figs2-searchlight-contralateral","figs9-interference-each-hemisphere"): print(c['id'],c['criterion'],'\n')
import yaml
a=yaml.safe_load(open('attempts/aimon-2019-01.yaml'))
print(yaml.dump(a['verifications'],sort_keys=False)[:3500])
E
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties'].get('verifications'),indent=1)[:5000])
print(json.dumps(s.get('$defs',{}).get('verification',{}),indent=1)[:4000])
E
```

Result: the fetched text is not kept.

```
figs9-interference-each-hemisphere The single minus dual difference in accuracy for each cluster and hemifield (four differences), each tested for a nonzero value as in Figure 4 (M1 to M3, header). Reproduced when all four are positive and reliable under the rules of M5, both of which are run; partially reproduced when two or three are. 

fig8b-contra-reflects-behavior Single peripheral condition. Neural RDMs from M6 and behavioral RDMs from M7 (header). As in stats_neuralbehaviouralcorr.m, per participant, hemifield, cluster and time point, the Spearman correlation of each half's RDM with each task RDM, averaged over the halves, then over the two contralateral combinations, tested for a nonzero value (M3). Reproduced when the correlation is positive and reliable for both tasks under the rules of M5, both of which are run; partially reproduced when for one task. RDMs from the full 12-fold decoding (M2), which the Methods' wording also allows, are shown as a variant. 

fig8b-contra-image-above-concept Correlations as in fig8b-contra-reflects-behavior. The image minus concept difference per participant and time point is tested for a nonzero value (M3, header). The linked code computes this difference for the plot but hands the undifferenced correlations of both tasks to the Bayes factor (stats_neuralbehaviouralcorr.m, moddiff.bf), which does not test the difference; the test the paper describes is the main result and the code's is shown as a variant. Reproduced when the difference is positive and reliable under the rules of M5, both of which are run. 

figs2-searchlight-contralateral As in run_ch_searchlight_multiclass.m, for each electrode with its nearest neighbors (4 channels) and time point, a linear discriminant classifier over all 36 stimuli with sixfold cross-validation over sequences and balanced partitions, per condition and hemifield, averaged over participants. The maps of Figure S2 are at 0, 90, 180 and 270 ms, each the mean over 5 ms either side in plot_F
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat run_preprocessing.m make_neural_rdms.m; sed -n 1,200p stats_neuralbehaviouralcorr.m; cat bayesfactor_R_wrapper.m | head -90
```

```
function run_preprocessing(partid)

    % preprocess hemifield eeg data:
    % interpolate bad channels
    % average rereference
    % high pass 0.1hz
    % low pass 100hz
    % epoch -200 to 800ms for each image
    % perform CSD/laplacian transformation on data
    % convert data to cosmomvpa format
    
    %% eeglab
    if isempty(which('eeglab'))
        addpath('~/Dropbox (Personal)/MATLAB/eeglab2021.1')
    end
    eeglab
    
    %% cosmomvpa
    if isempty(which('cosmo_wtf'))
         addpath('~/Dropbox/MATLAB/CoSMoMVPA/mvpa')
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/robinson-2025/.venv/bin | head -30; cat > $TMPDIR/probe.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time
files=H.list_files()
for n in files:
    if 'cosmomvpa' in n: print(n,files[n]['size'],files[n]['urls'][0][:120])
n=[k for k in files if 'CSD.mat' in k and 'sub-01' in k][0]
b=H.fetch(files[n]['urls'][0],headers={'Range':'bytes=0-600'}); print(b[:140],b[512:530])
op,lab=H.csd_matrix(files); print(lab,len(lab))
t=time.time(); b=H.read_file(files,'sub-02/eeg/sub-02_task-rsvp_eeg.eeg'); print(len(b),time.time()-t)
print(H.read_file(files,'sub-02/eeg/sub-02_task-rsvp_eeg.vhdr').decode()[:3000])
E
executed/robinson-2025/.venv/bin/python $TMPDIR/probe.py
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd  (uv venv -q $TMPDIR/dev --python 3.13 && uv pip install -q --python $TMPDIR/dev/bin/python -r entries/robinson-2025/requirements.lock.txt h5py) 2>&1 | tail -5
cat > $TMPDIR/csd.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time, io, h5py, numpy as np
files=H.list_files()
class R(io.RawIOBase):
    def __init__(s,f,block=2**20):
        s.url,s.size,s.pos,s.block,s.c,s.n=f["urls"][0],f["size"],0,block,{},0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s,o,w=0): s.pos=[0,s.pos,s.size][w]+o; return s.pos
    def readinto(s,b):
        n=min(len(b),s.size-s.pos)
        if n<=0: return 0
        a,z=s.pos//s.block,(s.pos+n-1)//s.block
        for k in range(a,z+1):
            if k not in s.c:
                s.c[k]=H.fetch(s.url,headers={"Range":f"bytes={k*s.block}-{min((k+1)*s.block,s.size)-1}"}); s.n+=1
        d=b"".join(s.c[k] for k in range(a,z+1)); o=s.pos-a*s.block
        b[:n]=d[o:o+n]; s.pos+=n; return n
t=time.time()
r=R(files["derivatives/cosmomvpa/sub-01_task-rsvp_cosmomvpa_CSD.mat"])
f=h5py.File(r,'r'); print(list(f),list(f['ds'])); f['ds'].visititems(lambda n,o: print(n,getattr(o,'shape',''),getattr(o,'dtype',''),getattr(o,'chunks','')))
print(time.time()-t,r.n)
s=f['ds/samples']; 
t=time.time(); x=s[:,:4] if s.shape[1]==9216 else s[:4]; print(x.shape,time.time()-t,r.n)
E
timeout 900 $TMPDIR/dev/bin/python $TMPDIR/csd.py
```

```
Exit code 139
['#refs#', 'ds'] ['a', 'fa', 'sa', 'samples']
a   
a/fdim   
a/fdim/labels (2, 1) object None
a/fdim/values (2, 1) object None
a/meeg (2,) uint64 None
fa   
fa/chan (57600, 1) float64 (7200, 1)
fa/time (57600, 1) float64 (7200, 1)
sa   
sa/condition (1, 9216) float64 (1, 4608)
sa/conditionlabel (1, 9216) object (1, 4608)
sa/correct (1, 9216) float64 (1, 4608)
sa/duration (1, 9216) float64 (1, 4608)
sa/eventnumber (1, 9216) float64 (1, 4608)
sa/istarget (1, 9216) float64 (1, 4608)
sa/onset (1, 9216) float64 (1, 4608)
sa/presentationnumber (1, 9216) float64 (1, 4608)
sa/response (1, 9216) float64 (1, 4608)
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^class R/,/^        b\[:n\]/p' $TMPDIR/csd.py > $TMPDIR/rcls.txt
cat > $TMPDIR/csd2.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time, io, h5py, numpy as np
exec(open(sys.argv[1]).read())
files=H.list_files(); t=time.time()
r=R(files["derivatives/cosmomvpa/sub-01_task-rsvp_cosmomvpa_CSD.mat"],2**16)
with h5py.File(r,'r') as f:
    s=f['ds/samples']; print('open',time.time()-t,r.n,flush=True)
    for i in (64*200+15,64*300+48,64*400+3):
        x=s[i]; print(i,x[:4],time.time()-t,r.n,flush=True)
    lab=f['ds/a/fdim/labels']; v=f['ds/a/fdim/values']
    c=f[v[0,0]]; print(c.shape,c.dtype,time.time()-t,flush=True)
    print([''.join(chr(q) for q in np.ravel(f[k][()])) for k in np.ravel(c[()])],time.time()-t,r.n)
E
cat > $TMPDIR/par.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time
from concurrent.futures import ThreadPoolExecutor
files=H.list_files(); F=files["derivatives/cosmomvpa/sub-01_task-rsvp_cosmomvpa_CSD.mat"]
t=time.time(); B=2**23
with ThreadPoolExecutor(16) as ex: n=sum(ex.map(lambda k: len(H.fetch(F["urls"][0],headers={"Range":f"bytes={k*B}-{(k+1)*B-1}"})),range(40)))
print('parallel MB/s',n/1e6/(time.time()-t))
E
timeout 75 $TMPDIR/dev/bin/python $TMPDIR/csd2.py $TMPDIR/rcls.txt & timeout 75 $TMPDIR/dev/bin/python $TMPDIR/par.py & wait; date -u
```

```
open 0.528801679611206 2
12815 [78.05371094 58.36621094 36.01367188  7.74511719] 1.4116268157958984 5
parallel MB/s 155.34474074088203
19248 [ 4.01367188 83.13671875 96.57617188 55.68676758] 2.5308992862701416 9
25603 [ 40.00195312  15.38574219   0.65039062 -28.06286621] 3.3858754634857178 12
(64, 1) object 3.634411334991455
['Fp1', 'Fz', 'F3', 'F7', 'FT9', 'FC5', 'FC1', 'C3', 'T7', 'TP9', 'CP5', 'CP1', 'Pz', 'P3', 'P7', 'O1', 'Oz', 'O2', 'P4', 'P8', 'TP10', 'CP6', 'CP2', 'C4', 'T8', 'FT10', 'FC6', 'FC2', 'F4', 'F8', 'Fp2', 'AF7', 'AF3', 'AFz', 'F1', 'F5', 'FT7', 'FC3', 'C1', 'C5', 'TP7', 'CP3', 'P1', 'P5', 'PO7', 'PO3', 'POz', 'PO4', 'PO8', 'P6', 'P2', 'CPz', 'CP4', 'TP8', 'C6', 'C2', 'FC4', 'FT8', 'F6', 'AF8', 'AF4', 'F2', 'FCz', 'Cz'] 3.6431615352630615 13
Tue Dec 29 21:55:19 UTC 2026
```

**Agent**

Targeted reads take about 1 s per feature, so the CSD epochs can be compared directly for every participant. Next I'm testing the 5 SD kurtosis rule, the CSD match and the fold counts in parallel.

**Agent calls Bash**

```bash
cd  
cat > $TMPDIR/kurt.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time, numpy as np
files=H.list_files()
for sub in map(int,sys.argv[1:]):
    t=time.time(); b=H.read_file(files,f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_eeg.eeg"); x=np.frombuffer(b,"<f4").reshape(-1,63); t1=time.time()-t
    names=[l.split('=')[1].split(',')[0] for l in H.read_file(files,f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_eeg.vhdr").decode().splitlines() if l.startswith('Ch') and '=' in l and ',' in l and not l.split('=')[1][0].isdigit()][:63]
    k=[]
    for c in range(63):
        v=x[:,c].astype(float); v-=v.mean(); s=v*v; k.append((s*s).mean()/s.mean()**2-3)
    k=np.array(k); q=np.sort(k)[max(round(6.3),1)-1:63-round(6.3)]
    z1=(k-k.mean())/k.std(ddof=1); z2=(k-q.mean())/q.std(ddof=1)
    print(sub,'plain',[names[i] for i in np.flatnonzero(abs(z1)>5)],'trimmed',[names[i] for i in np.flatnonzero(abs(z2)>5)], 'near', np.round(np.sort(abs(z2))[-8:],1),f'{t1:.0f}s {time.time()-t:.0f}s',flush=True)
E
cat > $TMPDIR/folds.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numpy as np
files=H.list_files()
for s in range(1,21,3):
    e=H.read_events(files,s); o=[]
    for c in (2,3):
        g=e[e.condition==c]
        for r in 'ab':
            h=H.halves(g,r); o.append([g.sequencenumber[h==q].nunique() for q in (0,1)])
    print(s,'single a,b; dual a,b',o)
E
P=$TMPDIR/dev/bin/python; timeout 100 $P $TMPDIR/kurt.py 1 2 3 & timeout 100 $P $TMPDIR/kurt.py 5 9 16 & timeout 100 $P $TMPDIR/folds.py & 
grep -n -i -A6 "right hemisphere\|contralateral stimuli" $TMPDIR/supp.txt 2>/dev/null | head -5; grep -n -B2 -A12 "S13" transcripts/robinson-2025/author.md | head -60; wait
```

**Agent calls Bash**

```bash
cd  uv pip install -q --python $TMPDIR/dev/bin/python pypdf; $TMPDIR/dev/bin/python -I -c "
import pypdf,sys
print('\n'.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))" paper/*.pdf > $TMPDIR/supp.txt; grep -n -i -E "contralateral stimuli|right hemisphere|S11|top 1" $TMPDIR/supp.txt | head -40; grep -n -i "right hemisphere\|commonality\|common variance" paper/*.txt | cut -c1-700 | tail -12; sed -n '/^def \|assert/p' tools/entry.py | head -60
```

```
2204-for k in zi: print(f"{k}: image model z = {zi[k]:.2f} (paper 20.96), concept model z = {zc[k]:.2f} (paper -9.68); p {2 * stats.norm.sf(abs(zi[k])):.2g}, {2 * stats.norm.sf(abs(zc[k])):.2g}; within {abs(zi[k] - 20.96) <= 2.1 and abs(zc[k] + 9.68) <= .97}")
2205-''')
2206:md("## Neural representations and behavior (Figure 8, Figure S13)\n\nNeural RDMs come from the dataset; the behavioral RDMs are the outside input.")
2207-code('''
2208-ZB = np.stack([H.rank_z(BEH[t][:, None])[:, 0] for t in ("image", "concept")])
2209-def neural_behaviour(cnt, tot):
2210-    """participant x hemifield x hemisphere x task x time, single condition; halves averaged when present"""
2211-    out = np.zeros((20, 2, 2, 2, 900))
2212-    for s in range(20):
2213-        for v in range(2):
2214-            for h in range(2):
2215-                c, n = cnt[s, 0, v, h], tot[s, 0, v, h]
2216-                if c.ndim == 2: c, n = c[None], n[None]
2217-                out[s, v, h] = np.mean([ZB @ H.rank_z(c[q] / n[q][:, None]) for q in range(len(c))], 0)
2218-    return out
--
3012-c("figs13-image-task-right-advantage",R,"""For contralateral stimuli the image task correlation is higher over the right hemisphere, sustained for 35 ms from 105 ms (peaks 0.152 against 0.087), and the concept task never has BF > 10 in favor of the left. All draws and both readings of the halves agree.
3013-When ipsilateral stimuli must show it too, only the pointwise rule holds (BF > 3 at 41 points, longest run of BF > 10 3 ms), and the sustained rule gives a partial result.""",
3014: d=["Assumption. The sentence does not say which stimuli it means. Contralateral stimuli are adopted, as the Supplementary Text on Figure S13 states its image task result \"for contralateral stimuli\", and the ipsilateral reading is shown."],a=True,base=B1)
3015-C1=(DC,DW,DB,DR)
[... 53 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 60,76p $TMPDIR/supp.txt; sed -n 138,150p $TMPDIR/supp.txt; sed -n 193p paper/*.txt; sed -n '/^def _local_data/,/^def python_of/p;/^def strip_conclusions/,/^def main/p' tools/entry.py; grep -n -i "kurt\|h5py\|segment" entries/robinson-2025/reproduce_robinson_2025.ipynb | cut -c1-200; cd $TMPDIR/code; grep -n "streams\|chunks\|partition\|demean" run_half_decoding.m; grep -n "moddiff.bf\|mu_all = squeeze\|nullInterval" stats_neuralbehaviouralcorr.m; grep -n "partition\|chunk\|balance\|nullInterval\|repeat\|randsample" run_decoding.m stats_decoding_peripheral.m run_ch_searchlight_multiclass.m stats_rsa_across.m; sed -n 150,160p stats_rsa_across.m; grep -n "corr(" stats_rsa_across.m
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the edits, starting with the helper: full raw check, kurtosis rule, CSD comparison, montage assertion, extra all-96 variants and the permutation mean.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit_helper.py <<'E'
p='entries/robinson-2025/hemifield.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
r('''  null (bayesfactor_R_wrapper.m, returnindex 2, M3), computed here by quadrature.
''','''  null (bayesfactor_R_wrapper.m, returnindex 2, M3), computed here by quadrature.
* Bad channels, checked only. Kurtosis beyond 5 SD over the 63 recorded channels (Methods, EEG recording and
  preprocessing; run_preprocessing.m, pop_rejchan with 'norm' on). The mean and SD are taken without the lowest and
  highest tenth of the channels, which is how EEGLAB normalizes there; the code does not say it.
''')
r('import io\nimport json','import io\nimport json')
r('import numba as nb\n','import h5py\nimport numba as nb\n')
r('''def read_events(files''','''class Remote(io.RawIOBase):
    """A file of the snapshot read by byte ranges, for h5py."""
    def __init__(self, entry, block=2 ** 16):
        self.url, self.size, self.pos, self.block, self.got = entry["urls"][0], entry["size"], 0, block, {}

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, self.size)[whence] + offset
        return self.pos

    def readinto(self, out):
        n = min(len(out), self.size - self.pos)
        if n <= 0:
            return 0
        first, last = self.pos // self.block, (self.pos + n - 1) // self.block
        for k in range(first, last + 1):
            if k not in self.got:
                stop = min((k + 1) * self.block, self.size) - 1
                self.got[k] = fetch(self.url, headers={"Range": f"bytes={k * self.block}-{stop}"})
        o = self.pos - first * self.block
        out[:n] = b"".join(self.got[k] for k in range(first, last + 1))[o:o + n]
        self.pos += n
        return n


def read_events(files''')
r('"frontal": np.zeros((nd,) + sh + (900,)),\n','"frontal": np.zeros((nd,) + sh + (900,)),\n           "large_all": np.zeros(sh + (900,)), "frontal_all": np.zeros(sh + (900,)),\n')
r('''                c, n = decode(Xm[even], y[even]''','''                for cl in ("large", "frontal"):          # variant, all 96 repeats of each word
                    c, n = decode(X[:, [pos[q] for q in CLUSTERS[cl][hi]]], y, seq, seeds[cl][0])
                    out[cl + "_all"][ci, vi, hi] = (c / n[:, None]).mean(0)
                c, n = decode(Xm[even], y[even]''')
a=s.index('def load_and_check('); b=s.index('def run_all(')
s=s[:a]+'''def kurtosis_rule(raw, limit=5):
    """Channels whose kurtosis lies more than `limit` SD from the mean, both taken without the extreme tenths."""
    k = np.empty(raw.shape[1])
    for c in range(raw.shape[1]):
        v = raw[:, c].astype(float)
        v -= v.mean()
        v *= v
        k[c] = (v * v).mean() / v.mean() ** 2 - 3
    cut = round(0.1 * len(k))
    q = np.sort(k)[max(cut, 1) - 1:len(k) - cut]
    return np.flatnonzero(np.abs(k - q.mean()) / q.std(ddof=1) > limit)


CSD_CHECK = [(ch, t) for ch in ("O1", "P7", "PO8", "P6") for t in (100, 200)]


def compare_csd(files, sub, cont, onsets, names, op):
    """This module's CSD epochs against the authors' epoched CSD file, for all trials at the channels and times of
    CSD_CHECK. Returns the channel labels' agreement, the lowest correlation and the largest difference over the SD."""
    with h5py.File(Remote(files[f"derivatives/cosmomvpa/sub-{sub:02d}_task-rsvp_cosmomvpa_CSD.mat"]), "r") as f:
        fdim = f["ds/a/fdim/values"]
        labels = ["".join(map(chr, np.ravel(f[k][()]))) for k in np.ravel(f[fdim[0, 0]][()])]
        rr, dd = [], []
        for ch, t in CSD_CHECK:
            theirs = f["ds/samples"][labels.index(ch) + len(labels) * (t + 100)]        # channels vary fastest
            mine = op[names.index(ch)] @ cont[:, onsets - 1 + t].astype(float)
            rr.append(np.corrcoef(theirs, mine)[0, 1])
            dd.append(np.abs(theirs - mine).max() / theirs.std())
    return labels == names, min(rr), max(dd)


def load_and_check(files, sub, op):
    """Deposited continuous data of one participant with its checks: 40 s near the start, the middle and the end
    compared with the raw recording (both relative to Cz, the recording reference, so the average reference drops
    out), the kurtosis rule on the whole raw recording, and the CSD epochs against the authors' file."""
    loaded = read_continuous(files, sub)
    cont, names, _, onsets, srate = loaded
    raw = np.frombuffer(read_file(files, f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_eeg.eeg"), "<f4").reshape(-1, 63)
    assert len(raw) == cont.shape[1]
    k, rr, dd, sd = slice(40_000, 80_000), [], [], []
    for share in (0.05, 0.5, 0.9):
        s0 = int(share * (len(raw) - 120_000))
        r = eeglab_filters(raw[s0:s0 + 120_000].T.astype(float) * RAW_SCALE)[:, k]
        z = cont[:, s0 + k.start:s0 + k.stop].astype(float)
        z = z[:63] - z[63]
        rr.append([np.corrcoef(a, b)[0, 1] for a, b in zip(r, z)])
        dd.append(np.abs(r - z).max(1))
        sd.append(z.std(1))
    rr, dd = np.array(rr), np.array(dd)
    differs = (rr < 0.999).any(0)
    rule = [names[i] for i in kurtosis_rule(raw)]
    bad = [names[i] for i in np.flatnonzero(differs)]
    same, r_csd, d_csd = compare_csd(files, sub, cont, onsets, names, op)
    return loaded, dict(sub=sub, samples=cont.shape[1], srate=srate, sd_uV=float(np.median(sd)),
                        max_diff_uV=float(np.median(dd[:, ~differs])), min_r=float(rr[:, ~differs].min()),
                        interpolated=bad, kurtosis_rule_agrees=rule == bad, csd_labels_agree=same,
                        csd_min_r=r_csd, csd_max_diff_sd=d_csd)


'''+s[b:]
r('''    op, _ = csd_matrix(files)
    parts''','''    op, montage = csd_matrix(files)
    parts''')
r('load_and_check, files, subjects[0])','load_and_check, files, subjects[0], op)')
r('load_and_check, files, subjects[i + 1])','load_and_check, files, subjects[i + 1], op)')
r('''            loaded, chk = nxt.result()
''','''            loaded, chk = nxt.result()
            assert loaded[1] == montage, "channel order differs from the CSD montage"
            chk["montage_agrees"] = loaded[1] == montage
''')
# raw segment reader is no longer used
a=s.index('def raw_segment('); b=s.index('def eeglab_filters(')
s=s[:a]+'RAW_SCALE = 0.0488281                       # uV per unit, from the .vhdr files\n\n\n'+s[b:]
r('''    Returns observed (3 x time: unique 1, unique 2, common)
    and the maximum over permutations.''','''    Returns observed (3 x time: unique 1, unique 2, common),
    the maximum over permutations and their mean, the R2 expected from noise.''') if s.count('''    Returns observed (3 x time: unique 1, unique 2, common)
    and''') else r('''Returns observed (3 x time: unique 1, unique 2, common)
    and the maximum over permutations.''','''Returns observed (3 x time: unique 1, unique 2, common),
    the maximum over permutations and their mean, which is the R2 expected from noise.''')
r('return est[:, 0], est[:, 1:].max(1)','return est[:, 0], est[:, 1:].max(1), est[:, 1:].mean(1)')
open(p,'w').write(s)
q='entries/robinson-2025/requirements.in'; t=open(q).read(); open(q,'w').write('h5py\n'+t)
E
python $TMPDIR/edit_helper.py; grep -n "Returns observed" -A3 entries/robinson-2025/hemifield.py; grep -n "two hemi\|def hemisphere_rsa" entries/robinson-2025/hemifield.py
cat > $TMPDIR/t1.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time, resource
files=H.list_files(); op,m=H.csd_matrix(files); t=time.time()
s=int(sys.argv[1]); l,c=H.load_and_check(files,s,op); print(c, l[1]==m, round(time.time()-t),'s', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
for s in 1 13; do timeout 110 $TMPDIR/dev/bin/python $TMPDIR/t1.py $s & done; wait
```

```
787:    last axis when Y is pairs x time x participants. Returns observed (3 x time: unique 1, unique 2, common),
788-    the maximum over permutations and their mean, which is the R2 expected from noise. perm 'labels' permutes the stimuli of the RDM, 'cells' its 630 cells."""
789-    Y = Y.reshape(630, 900, -1).astype(np.float64)
790-    Y = Y - Y.mean(0)
746:def hemisphere_rsa(D, draw, reading, pairs=None, words="half"):
{'sub': 1, 'samples': 2295860, 'srate': 1000.0, 'sd_uV': 11.875661947324536, 'max_diff_uV': 0.0007193962978000457, 'min_r': 0.9999999927894343, 'interpolated': [], 'kurtosis_rule_agrees': True, 'csd_labels_agree': True, 'csd_min_r': np.float64(0.9999999697523151), 'csd_max_diff_sd': np.float64(0.005003396599486599)} True 28 s 1.797228 GB
{'sub': 13, 'samples': 3133580, 'srate': 1000.0, 'sd_uV': 15.870792069900347, 'max_diff_uV': 0.0010082607245394115, 'min_r': 0.9999999957567669, 'interpolated': ['Oz', 'CP2', 'P2'], 'kurtosis_rule_agrees': True, 'csd_labels_agree': True, 'csd_min_r': np.float64(0.99999996663208), 'csd_max_diff_sd': np.float64(0.005758619999299137)} True 35 s 2.2091 GB
```

**Agent calls Bash**

```bash
cd  grep -n -A12 "Table S1\b" $TMPDIR/supp.txt | tail -20
cat > $TMPDIR/edit_nb.py <<'E'
import json
p='entries/robinson-2025/reproduce_robinson_2025.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def r(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a[:70]); put(i,t.replace(a,b))
def add(i,t): put(i,src(i).rstrip('\n')+'\n'+t.strip('\n'))
def insert(after,new,typ,t):
    k=[c['id'] for c in nb['cells']].index(after); c={'cell_type':typ,'id':new,'metadata':{},'source':t.strip('\n').splitlines(True)}
    if typ=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c); C[new]=c
r('c000','it compares each with its raw recording.','it compares each with its raw recording, and the current source density epochs with the authors\' own (`derivatives/cosmomvpa`).')
t=src('c000'); a=t.index('Random draws.'); b=t.index('Claims. All 49'); put('c000',t[:a]+'''Random draws. The decodings are costly and shared by many claims, so most claims do not have a draw of their own. Each family of draws takes the seed of one claim, and the data check prints the seeds.

| Draw | Seed of | Used by |
|---|---|---|
| Word trials, 12-fold decoding | `fig2a-single-left-hemisphere` | every claim of Figures 2 to 4, S6 to S9 and S14, and the neural RDMs of Figure 8C |
| Word trials, split halves | `fig5b-shared-representations`, plus 1 for the second reading of the halves | every claim of Figures 5, 6, 8B and S10 to S13 |
| Word trials, larger and frontal clusters; balancing of the searchlight | `figs3s4-larger-clusters`, `figs5-frontal-minimal-decoding`, `figs2-searchlight-contralateral` | that claim |
| Permutations of the commonality analysis | `fig8c-image-unique-both` | the four claims of Figure 8C |

Every result is computed under that seed (draw 0) and under the seed plus 1000, 2000, 3000 and 4000 (draws 1 to 4). Draw 0 decides the outcome. Claims that share a draw are not independent tests of how much the draw matters. The summary lists the outcomes that change with it.

'''+t[b:])
add('c003','''print("participants.tsv in the order sub-01 to sub-20:", people.participant_id.tolist() == [f"sub-{s:02d}" for s in H.SUBJECTS])''')
add('c004','''
print("every channel order equals the CSD montage:", bool(CHECK.montage_agrees.all()), "; kurtosis rule gives the interpolated channels in",
      int(CHECK.kurtosis_rule_agrees.sum()), "of 20; CSD epochs against the authors' file: lowest correlation", f"{CHECK.csd_min_r.min():.8f},",
      "largest difference", f"{CHECK.csd_max_diff_sd.max():.4f} SD, at", H.CSD_CHECK)
print("seeds of draw 0:", {k: (c, H.claim_seed(c, e)) for k, (c, e) in H.SEED_CLAIM.items()})''')
r('c002','which also compares the deposited continuous data with the raw recordings.','which also compares the deposited continuous data with the raw recordings (40 s near the start, the middle and the end), the interpolated channels with the 5 SD kurtosis rule on the whole raw recording, and the CSD epochs with the authors\' epoched file (all trials at four channels and two times).')
add('c011','''
print("\\nDifference from Table 1 over the eight combinations: largest and mean absolute difference")
for n in SETS:
    on = [abs(TAB[(n,) + k]["onset"] - PAPER[k][0]) for k in PAPER]; pk = [abs(TAB[(n,) + k]["peak"] - PAPER[k][1]) for k in PAPER]
    ac = [abs(TAB[(n,) + k]["acc"] - PAPER[k][2]) for k in PAPER]
    print(f"{n:10s} onset {max(on)} and {np.mean(on):.1f} ms; peak time {max(pk)} and {np.mean(pk):.1f} ms; peak accuracy {max(ac):.2f} and {np.mean(ac):.2f} points")''')
add('c037','''
print("variants for words alone")
W = H.pairs_within(H.WORDS)
for nm, k in (("all 96 repeats", "all"), ("even draw", "even")):
    A = (D[k][..., W, :] / D[k + "_n"][..., W, None]).mean(-2)[:, 0]; a = 100 * A.mean(0).max(-1)
    show(H.effect(A[:, 0, 1] - A[:, 1, 0]), f"{nm} words contra RH minus LH"); show(H.effect(A[:, 1, 1] - A[:, 0, 0]), f"{nm} words ipsi RH minus LH")
    print(f"{nm} words: peak contra RH {a[0, 1]:.2f} LH {a[1, 0]:.2f}; ipsi RH {a[1, 1]:.2f} LH {a[0, 0]:.2f} %")''')
put('c075','''## Representations across the hemispheres (Figure 5, Figures S10 and S11)

**Which split halves decide.** The claims file (M6) gives two readings, and both are run for every claim.

- (a) Halves are odd and even sequence numbers, and each fold holds one sequence number.
- (b) As in the linked code, halves are alternate sequences in order of presentation. `run_half_decoding.m` lines 115 to 122 have `streams = unique(dsh.sa.streamnumber)`, `dsbe = cosmo_slice(dsh,ismember(dsh.sa.streamnumber,streams(h:2:end)))` and `dsbe.sa.chunks = dsbe.sa.sequencenumber`.

When the two readings give one outcome, that is the outcome. When they differ, reading (a) decides, for every claim on split halves alike, as an assumption. The Methods (Representational similarity analyses) say "based on odd or even sequences (i.e., using sixfold cross-validation to decode stimulus pairs)". The table below shows that reading (a) gives six folds everywhere and reading (b) does not with single stimuli. Where the Methods and the code disagree, the Methods come first. The rule was set after both sets of results had been seen, and it goes against the paper in Figures 5D and S10.

For every draw and both readings the correlation matrices are then reduced to what the claims need.''')
insert('c075','c075b','code','''
rows = []
for s, e in EV.items():
    r = dict(sub=s)
    for c in (2, 3):
        g = e[e.condition == c]
        for q in H.READINGS:
            h = H.halves(g, q); f = [g[h == k].groupby("sequencenumber").size() for k in range(2)]
            both = len(set(f[0].index) & set(f[1].index))
            r[f"{['single', 'dual'][c - 2]} {q}"] = f"{len(f[0])}, {len(f[1])} folds; {min(x.min() for x in f)}-{max(x.max() for x in f)} trials; {both} shared"
    rows.append(r)
print("folds in each half, trials per fold (both hemifields), and sequence numbers present in both halves")
print(pd.DataFrame(rows).to_string(index=False))''')
r('c076','def both_readings(f, adopt="a"):\n    """Outcomes under reading a and b of the split halves, for the five draws."""','def both_readings(f):\n    """Outcomes under reading a and b of the split halves, for the five draws. Reading a decides when they differ."""')
r('c076','halves by sequence number (a):','halves by sequence number (a, decides):')
t=src('c125'); a=t.index('print("check with the rounded'); b=t.index('\n',a)
put('c125',t[:a]+'''for nm, v in (("two decimals of the Results", (.81, .28, .30, .59, .61)), ("three decimals of Table S1", (.811, .279, .301, .593, .612))):
    print(f"check with the {nm}: image model", {k: round(z, 2) for k, z in dependent(v[0], v[1], v[4]).items()}, "concept model", {k: round(z, 2) for k, z in dependent(v[2], v[3], v[4]).items()})'''+t[b:])
r('c136','# the linked code passes the 900 x 2 x 20 array of undifferenced correlations: 40 values per time point','''# stats_neuralbehaviouralcorr.m, lines 190 to 194: mu_all = squeeze(s.mu_all(:,1,:)-s.mu_all(:,2,:)) gives the plotted mean, but
# s.moddiff.bf = bayesfactor_R_wrapper(s.mu_all,...) passes the 900 x 2 x 20 array of undifferenced correlations. The wrapper writes
# it with writematrix and tests each row (bayesfactor_R_wrapper.m, "for (row in 1:nrow(X))"), so 40 values per time point''')
put('c150','''### Commonality analysis (Figure 8C)

The four combinations of the open choices: regression on the group mean RDM or on each participant's RDM, and permutation of the stimulus labels or of the 630 cells. When the units differ, the group mean RDM decides, as an assumption, because `make_neural_rdms.m` builds group mean contralateral and ipsilateral RDMs (`rdm.periph_contra`, `rdm.periph_ipsi`) and the claims file takes that as support.

Each of the five draws pairs a draw of word trials (the seed of `fig2a-single-left-hemisphere`) with a set of permutations (the seed of `fig8c-image-unique-both`).

R2 is not zero for noise. The mean over the permutations gives what noise alone yields, and it is subtracted in a variant of the common share.''')
r('c151','o, mx = COM[d, sd, u, p]','o, mx, _ = COM[d, sd, u, p]')
add('c162','''
print("\\nvariant, R2 expected from noise (mean over permutations) subtracted from each part, all points after onset")
for d in range(H.DRAWS):
    for u, p in COMBOS:
        v = {sd: (COM[d, sd, u, p][0] - COM[d, sd, u, p][2])[:, POST].sum(1) for sd in ("contra", "ipsi")}
        nz = COM[d, "ipsi", u, p][2][:, POST].mean(1)
        print(f"draw {d} {u} RDM, {p}: common share contra {v['contra'][2] / v['contra'].sum():.3f}, ipsi {v['ipsi'][2] / v['ipsi'].sum():.3f}; "
              f"noise level per point, ipsi: unique image {nz[0]:.5f}, unique concept {nz[1]:.5f}, common {nz[2]:.5f}")''')
r('c166','print("neighbours of O1, PO8, Cz:", [names[nbi[list(names).index(k)]].tolist() for k in ("O1", "PO8", "Cz")])','print("each electrode with its three nearest:", "; ".join(names[i] + ": " + " ".join(names[i2] for i2 in nbi[i][1:]) for i in range(64)))')
r('c169','def trend(X, d):','def trend(X, d, tag=None):')
r('c169','print(f"draw {d} {[','print(f"{tag or f\'draw {d}\'} {[')
add('c169','''
print("all 96 repeats:", trend(D["large_all"][:, None], 0, "all 96"))''')
r('c172','def frontal(d):','def frontal(d, X=FT, tag=None):\n    tag = tag or f"draw {d}"')
r('c172','x = FT[:, d, c, v, h]','x = X[:, d, c, v, h]')
r('c172','post = TAB[f"draw {d}", c, v, h]','post = TAB[tag, c, v, h]')
r('c172','print(f"draw {d} {LAB(c, v, h)} frontal','print(f"{tag} {LAB(c, v, h)} frontal')
add('c172','''
print("all 96 repeats:", frontal(0, D["frontal_all"][:, None], "all 96"))''')
r('c175','print("right-handed:", int(RHD.sum()))','print("right-handed:", int(RHD.sum()), people.participant_id[RHD].tolist())')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat; cp entries/robinson-2025/reproduce_robinson_2025.ipynb $TMPDIR/orig.ipynb; python $TMPDIR/edit_nb.py && git diff --stat; python - <<'E'
p='entries/robinson-2025/hemifield.py'; s=open(p).read()
s=s.replace("""    the maximum over permutations and their mean, which is the R2 expected from noise. perm 'labels' permutes the stimuli of the RDM, 'cells' its 630 cells.\"\"\"""","""    the maximum over permutations and their mean, which is the R2 expected from noise. perm 'labels' permutes the
    stimuli of the RDM, 'cells' its 630 cells.\"\"\""""); open(p,'w').write(s)
E
date -u
```

```
70-reflected much larger variance in the neural signal than the concept task in both hemispheres for 
71-contralateral stimuli, but this difference was reduced for ipsilateral stimuli. 
72-Right-handers only 
73-Three participants in our sample were either left-handed or ambidextrous. Non-right-handers are 
74-known to vary on their hemispheric lateralization relative to right handers. Decoding results from 
75-the right handers only (N = 17) reveal that the same trends apply as to the whole group (Figure 
76-S14). 
77-Figures 
78-Figure S1. Behavioural accuracy in detecting colour change targets, as a function of target 
--
174:Table S1. Spearman correlations between behaviour on the odd-one-out tasks and stimulus 
175-models based on image characteristics or stimulus concept. 
176-'Image Task' 'Concept Task' 'Image Model' 'Concept Model' 
177-'Image Task' 0.612* 0.811* 0.301* 
178-'Concept Task' 0.279* 0.593* 
179-'Image Model' -0.062
180-Note. Behaviour on the image task and concept task were significantly correlated with both 
181-stimulus models. The image and concept models were not significantly correlated (p = .117). The 
182-image model was more strongly correlated with the image task than the concept task, and the 
183-concept model was more strongly correlated with the concept task. *p < .001.  
[... 10 more lines not kept]
```

**Agent**

Before the full pass, a one-participant smoke test of the changed helper, alongside the dependency lock.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/smoke.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numpy as np, time
t=time.time(); D,C=H.run_all(H.list_files(),[1]); print(C.T); print({k:np.shape(v) for k,v in D.items()}, time.time()-t)
print(D['large_all'][0].max(-1), D['frontal_all'][0].max(-1), D['full'].any(), sum(v.nbytes for v in D.values() if hasattr(v,'nbytes'))/1e9)
x=np.random.default_rng(1).random((630,900)); o,m,a=H.commonality(x,np.random.default_rng(2).random(630),np.random.default_rng(3).random(630),"labels",50,np.random.default_rng(4)); print(o.mean(1),a.mean(1))
E
(timeout 170 $TMPDIR/dev/bin/python $TMPDIR/smoke.py; echo smoke $?) & (python tools/entry.py lock entries/robinson-2025 2>&1 | tail -3; git diff --stat entries) & wait; date -u
```

```
wrote robinson-2025/requirements.lock.txt (Python 3.13, with hashes)
 entries/robinson-2025/entry.yaml                   |   1 +
 entries/robinson-2025/hemifield.py                 | 130 +++++++++++++++++----
 .../robinson-2025/reproduce_robinson_2025.ipynb    | 120 +++++++++++++++----
 entries/robinson-2025/requirements.in              |   1 +
 entries/robinson-2025/requirements.lock.txt        |  51 ++++++++
 5 files changed, 255 insertions(+), 48 deletions(-)
smoke 124
Tue Dec 29 22:01:43 UTC 2026
```

**Agent**

The smoke test hit its 170 s cap. I need to know whether that's a real slowdown or just this machine, so I'm timing the stages separately.

**Agent calls Bash**

```bash
cd  git diff entries/robinson-2025/entry.yaml | tail -4; cat > $TMPDIR/tm.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numpy as np, time
g=np.random.default_rng(0); T0=time.time()
y=np.repeat(np.arange(36),48); f=g.integers(0,12,len(y))
for F in (6,6,13):
    X=g.normal(size=(len(y),F,900)).astype(np.float32); t=time.time(); H.decode(X,y,f,1); print(F,'decode',round(time.time()-t,1),flush=True)
seq=f; Xs=g.normal(size=(len(y),64,33)).astype(np.float32); nb=np.arange(256).reshape(64,4)%64
t=time.time(); H.searchlight(Xs,y,seq,nb,g); print('searchlight',round(time.time()-t,1))
E
timeout 80 $TMPDIR/dev/bin/python $TMPDIR/tm.py; uptime; lscpu | grep "Model name"
```

```
+python: "3.13"
 notebooks:
 - path: reproduce_robinson_2025.ipynb
   title: Reproducing Robinson et al. (2025) from OpenNeuro ds005087
6 decode 16.1
6 decode 0.2
13 decode 0.7
searchlight 0.7
 22:02:08 up 43 min,  0 users,  load average: 2.68, 1.44, 0.70
Model name:                              AMD EPYC 9V74 80-Core Processor
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev.py <<'E'
import sys, json, os, pickle, io, contextlib, time, traceback
sys.path.insert(0,'entries/robinson-2025'); import matplotlib; matplotlib.use('Agg')
import hemifield as H
tmp=os.environ['TMPDIR']; cache=tmp+'/D.pkl'; run=H.run_all
def cached(files,**k):
    if not os.path.exists(cache):
        out=run(files,log=lambda m: print(m,file=sys.stderr,flush=True)); pickle.dump(out,open(cache,'wb'),protocol=5)
    return pickle.load(open(cache,'rb'))
H.run_all=cached; g={'__name__':'__main__'}; bad=0; f=open(tmp+'/dev_out.txt','w')
for c in json.load(open('entries/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']:
    if c['cell_type']!='code': continue
    b=io.StringIO(); t=time.time()
    try:
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),c['id'],'exec'),g)
    except Exception: bad+=1; b.write(traceback.format_exc()); print('FAIL',c['id'],traceback.format_exc()[-400:],flush=True)
    f.write(f"\n===== {c['id']} {c['metadata'].get('tags','')} {time.time()-t:.0f}s\n"+b.getvalue()); f.flush()
print('failed cells',bad)
E
time $TMPDIR/dev/bin/python $TMPDIR/dev.py 2>$TMPDIR/dev_err.txt; tail -3 $TMPDIR/dev_err.txt; ls -la $TMPDIR/D.pkl; date -u
```

```
failed cells 0

real	58m15.861s
user	175m12.185s
sys	6m46.871s
sub-18 done, 2880 s
sub-19 done, 3037 s
sub-20 done, 3189 s
-rw-r--r-- 1 runner runner 2836033232 Dec 29 22:55 /tmp/claude-1001/D.pkl
Tue Dec 29 23:00:34 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep done $TMPDIR/dev_err.txt | tr '\n' ' '; grep -E "^=====" $TMPDIR/dev_out.txt | awk '{print $NF,$2}' | sort -rn | head -8
cat > $TMPDIR/cells.py <<'E'
import sys,re,os
t=open(os.environ['TMPDIR']+'/dev_out.txt').read().split('\n===== ')
for c in t:
    if c.split(' ')[0] in sys.argv[1:]: print('=====',c)
E
python $TMPDIR/cells.py c004 c011 c075b c125 | cut -c1-420
python $TMPDIR/cells.py c037 c162 c169 c172 c166 | grep -E "all 96|even draw|variant|common share contra|three nearest|outcome" | cut -c1-1900
cat > $TMPDIR/tm2.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numpy as np, time, threading
g=np.random.default_rng(0); y=np.repeat(np.arange(36),48); f=g.integers(0,12,len(y)); X=g.normal(size=(len(y),13,900)).astype(np.float32)
def go(n,F): 
    t=time.time(); [H.decode(X[:,:F],y,f,1) for _ in range(n)]; return round((time.time()-t)/n,3)
go(1,6); go(1,13); print('alone 6ch',go(10,6),'13ch',go(5,13),flush=True)
stop=[0]; raw=g.normal(size=(1_000_000,63)).astype(np.float32)
def bg():
    while not stop[0]: H.kurtosis_rule(raw)
th=threading.Thread(target=bg); th.start(); print('with loader 6ch',go(10,6),'13ch',go(5,13)); stop[0]=1; th.join()
E
timeout 80 $TMPDIR/dev/bin/python $TMPDIR/tm2.py
```

```
sub-01 done, 211 s sub-02 done, 368 s sub-03 done, 525 s sub-04 done, 681 s sub-05 done, 837 s sub-06 done, 994 s sub-07 done, 1151 s sub-08 done, 1309 s sub-09 done, 1465 s sub-10 done, 1623 s sub-11 done, 1779 s sub-12 done, 1935 s sub-13 done, 2093 s sub-14 done, 2250 s sub-15 done, 2405 s sub-16 done, 2563 s sub-17 done, 2722 s sub-18 done, 2880 s sub-19 done, 3037 s sub-20 done, 3189 s 3196s c004
205s c076
48s c128
12s c007
12s c003
11s c151
3s c114
2s c011
===== c004 ['sanity-signal'] 3196s
 sub  samples  srate   sd_uV  max_diff_uV  min_r                  interpolated  kurtosis_rule_agrees  csd_labels_agree  csd_min_r  csd_max_diff_sd  montage_agrees
   1  2295860 1000.0 11.8757       0.0007    1.0                            []                  True              True        1.0           0.0050            True
   2  2044200 1000.0 10.7974       0.0017    1.0                         [FT7]                  True              True        1.0           0.0031            True
   3  2789600 1000.0 20.0511       0.0015    1.0                 [Oz, C4, POz]                  True              True        1.0           0.0054            True
   4  2045760 1000.0 15.2300       0.0010    1.0          [Fp1, Fp2, AF3, FCz]                  True              True        1.0           0.0102            True
   5  2015740 1000.0 14.2455       0.0038    1.0                 [Fp1, C3, P3]                  True              True        1.0           0.0020            True
   6  2100820 1000.0 14.7415       0.0010    1.0                     [Fp1, C3]                  True              True        1.0           0.0142            True
   7  2139840 1000.0 11.5538       0.0013    1.0                            []                  True              True        1.0           0.0059            True
   8  2129160 1000.0 11.3982       0.0019    1.0                         [CP4]                  True              True        1.0           0.0058            True
   9  2105660 1000.0 14.2332   
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/tm3.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numba as nb, numpy as np, time, threading
@nb.njit(nogil=True,fastmath=True)
def kurt(v):
    m=0.0
    for x in v: m+=x
    m/=len(v); a=0.0; b=0.0
    for x in v:
        q=(x-m)**2; a+=q; b+=q*q
    return (b/len(v))/(a/len(v))**2-3
g=np.random.default_rng(0); y=np.repeat(np.arange(36),48); f=g.integers(0,12,len(y)); X=g.normal(size=(len(y),13,900)).astype(np.float32)
raw=g.normal(size=(1_000_000,63)).astype(np.float32); v=raw[:,0].astype(float)
w=v-v.mean(); print('same',kurt(v),(w**4).mean()/(w**2).mean()**2-3)
def go(n,F):
    t=time.time(); [H.decode(X[:,:F],y,f,1) for _ in range(n)]; return round((time.time()-t)/n,3)
ref=[H.decode(X[:,:6],y,f,1)[0]]; go(1,13)
stop=[0]
def bg(k):
    while not stop[0]:
        if k=='py': H.kurtosis_rule(raw)
        elif k=='nb': [kurt(raw[:,c].astype(float)) for c in range(63)]
        else: H.eeglab_filters(raw[:120000].T.astype(float))
for n in (4,3):
    nb.set_num_threads(n); print(n,'threads alone',go(8,6),go(3,13), 'identical',(H.decode(X[:,:6],y,f,1)[0]==ref[0]).all(),flush=True)
    for k in ('py','nb','filt'):
        stop[0]=0; th=threading.Thread(target=bg,args=(k,)); th.start(); print(n,k,go(8,6),go(3,13),flush=True); stop[0]=1; th.join()
E
timeout 100 $TMPDIR/dev/bin/python $TMPDIR/tm3.py
```

```
same -0.00024378575376715617 -0.00024378575377603795
4 threads alone 0.179 0.674 identical True
4 py 0.801 1.296
4 nb 0.497 1.099
4 filt 0.778 1.224
3 threads alone 0.2 0.732 identical True
3 py 0.263 0.967
3 nb 0.251 0.952
3 filt 0.233 0.895
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='entries/robinson-2025/hemifield.py'; s=open(p).read()
a='''    parts, checks, t0 = [], [], time.time()
'''
assert s.count(a)==1
s=s.replace(a,a+'''    threads = nb.get_num_threads()
    nb.set_num_threads(max(1, threads - 1))     # one core stays free for the loader; the results do not depend on it
''')
a='''            log(f"sub-{sub:02d} done, {time.time() - t0:.0f} s")
'''
assert s.count(a)==1
s=s.replace(a,a+'''    nb.set_num_threads(threads)
'''); open(p,'w').write(s)
import json,os,re
new={}
for c in ('\n'+open(os.environ['TMPDIR']+'/dev_out.txt').read()).split('\n===== ')[1:]:
    h,b=c.split('\n',1); new[h.split(' ')[0]]=[l for l in b.split('\n') if l.strip()]
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    old=[l for o in c['outputs'] if 'text' in o for l in ''.join(o['text']).split('\n') if l.strip()]
    miss=[l for l in old if l not in new[c['id']]]
    if miss: print(c['id'],c['metadata'].get('tags'),len(old),'lines, not found:',len(miss),miss[0][:140])
E
python $TMPDIR/cells.py c177 | tail -3 | cut -c1-200; ls schemas; python - <<'E'
import yaml
from collections import Counter
r=yaml.safe_load(open('attempts/robinson-2025-01.yaml'))
print(Counter(o['outcome'] for o in r['outcomes']), [o['claim'] for o in r['outcomes'] if o.get('assumed')].__len__(), [o['claim'] for o in r['outcomes'] if o.get('seed_sensitive')].__len__())
print([k for k in r])
E
date -u
```

```
c004 ['sanity-signal'] 41 lines, not found: 41 sub-01 done, 117 s
c078 ['claim:fig5b-shared-representations'] 12 lines, not found: 1 outcomes, halves by sequence number (a): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
c081 ['claim:fig5b-single-more-reliable-than-dual'] 15 lines, not found: 1 outcomes, halves by sequence number (a): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
c084 ['claim:fig5b-highest-correlations-contra-earlier'] 27 lines, not found: 1 outcomes, halves by sequence number (a): [('not', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('not', 'reprod
c087 ['claim:fig5c-contra-times-earlier'] 27 lines, not found: 1 outcomes, halves by sequence number (a): [('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reprod
c091 ['claim:fig5d-single-delay-asymmetry'] 28 lines, not found: 1 outcomes, halves by sequence number (a): [('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not')]
c094 ['claim:fig5d-dual-no-asymmetry'] 27 lines, not found: 1 outcomes, halves by sequence number (a): [('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reprod
c097 ['claim:figs10-objects-only-asymmetry'] 85 lines, not found: 2 outcomes, halves by sequence number (a): [('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not'), ('not', 'not')]
c100 ['claim:figs11-asymmetry-each-hemifield'] 12 lines, not found: 1 outcomes, halves by sequence number (a): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
c105 ['claim:fig6-contra-within-above-across'] 14 lines, not found: 1 outcomes, halves by sequence number (a): [('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reproduced', 'reproduced'), ('reprod
c108 ['claim:fig6-ipsi-within-equals-across'] 32 lines, not found: 1 outcomes, halves by sequence number (a): ['reproduced', 'reproduced', 'reproduced', 'reproduced',
[... 22 more lines not kept]
```

**Agent**

Every earlier number is unchanged; only relabelled lines differ. No outcome needs to change, so I'm writing the conclusions, README, record and round-1 verification entry.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/text.py <<'E'
import json,re,yaml,sys
R='attempts/robinson-2025-01.yaml'; N='entries/robinson-2025/reproduce_robinson_2025.ipynb'; M='entries/robinson-2025/README.md'
raw=open(R).read(); rec=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical', dump(rec)==raw)
nb=json.load(open(N)); O={o['claim']:o for o in rec['outcomes']}
con={}
for i,c in enumerate(nb['cells']):
    t=[x[6:] for x in c['metadata'].get('tags',[]) if x.startswith('claim:')]
    if t: con[t[0]]=nb['cells'][i+1]; assert ''.join(con[t[0]]['source']).startswith('**Result:'),t
def edit(cl,new=None,sub=None):
    c=con[cl]; t=''.join(c['source']); n=O[cl]['notes']
    if sub:
        assert t.count(sub[0])==1 and n.count(sub[0])==1,(cl,sub[0],t.count(sub[0]),n.count(sub[0])); t=t.replace(*sub); n=n.replace(*sub)
    if new: t+=' '+new; n+=' '+new
    c['source']=t.splitlines(True); O[cl]['notes']=n
edit('fig3a-dual-left-hemisphere',"All eight onsets of Table 1 come within 1 ms with all 96 repeats and within 9 to 59 ms in the draws of 48, which suggests, and does not prove, that the published figures kept all 96.")
edit('figs7s8-faces-words-right-numerically-stronger',"With all 96 repeats words peak at 51.85% on the right and 51.47% on the left, which would reproduce the claim, and with the even draw at 51.76 and 51.79%. Neither variant has a sustained difference for words.")
edit('fig4-interference-after-150ms',"The even draw and all 96 repeats have their first sustained run at 231 and 230 ms for contralateral and at 193 and 194 ms for ipsilateral stimuli (previous two sections), later than 150 ms. Four of five draws give a partial result, so the outcome is weakly supported for contralateral stimuli.")
edit('table1-onsets-contra-before-ipsi',"With all 96 repeats the ipsilateral onsets are 96, 90, 99 and 84 ms, also a partial result, because 90 ms is not after 90 ms.")
edit('table1-dual-peak-times',"With all 96 repeats every time is within limits and every order holds.")
edit('fig5c-contra-times-earlier',"The medians give this partial result in all five draws of the code's halves.")
edit('fig8c-common-share-larger-ipsi',"The reverse order comes from noise. R2 is about 0.0016 for each unique part with permuted RDMs and near 0 for the common part, which lowers the share where the signal is weak. With that level subtracted the shares per participant are 9.5% ipsilateral against 8.4% contralateral (labels permuted) and 11.8 against 8.9% (cells permuted), and on the group mean RDM 33.7 against 17.6%. In the other draws the subtracted shares keep this order, except per participant with labels permuted in draw 4 (5.4 against 6.5%). Per participant the ipsilateral share is not much larger.")
edit('figs3s4-larger-clusters',"With all 96 word repeats both orders hold in all four cases too.")
edit('figs5-frontal-minimal-decoding',"With all 96 word repeats there is no sustained run (longest 7 ms) and no point before the posterior onset.")
# deviations and findings
def everywhere(a,b,n=None):
    k=0
    for o in rec['outcomes']:
        for i,d in enumerate(o.get('deviations',[])):
            if a in d: o['deviations'][i]=d.replace(a,b); k+=1
    assert k and (n is None or k==n),(k,a[:50]); print(k,'x',a[:50])
everywhere('The notebook compares 40 s of each file with the raw recording.','The notebook compares three stretches of 40 s of each file with the raw recording, the interpolated channels with the 5 SD kurtosis rule, and the CSD epochs with the authors\' own file (derivatives/cosmomvpa).')
everywhere("The code's halves, alternate sequences in presentation order, are shown beside them.","They give six folds in every participant and condition. The code's halves, alternate sequences in presentation order, give 7 to 11 folds with single stimuli and are shown beside them.")
everywhere("The permutations and the word draw both change with the seed; the permutation seed is that of fig8c-image-unique-both for the four commonality claims.","Each of the five draws pairs a draw of word trials (seed of fig2a-single-left-hemisphere) with a set of permutations (seed of fig8c-image-unique-both, for the four commonality claims).")
everywhere("and the top 1% is adopted because it is the paper's own definition in Figure S11.","and the top 1% is adopted because it is the paper's own definition in Figure S11 and because the legend of Figure 5B speaks of the highest correlations in the plural.")
everywhere("as make_neural_rdms.m builds group mean contralateral and ipsilateral RDMs;","as make_neural_rdms.m builds group mean contralateral and ipsilateral RDMs, which the criterion of fig8c-image-unique-both takes as support;")
F=rec['findings']
def fsub(k,a,b): assert F[k]['statement'].count(a)==1,(k,F[k]['statement']); F[k]['statement']=F[k]['statement'].replace(a,b)
fsub(3,'and balance only the training sets.','and balance only the training sets. With all 96 the eight onsets of Table 1 are recovered within 1 ms and the eight peak accuracies within 0.12 points; draws of 48 miss an onset by up to 9 to 59 ms. This suggests, and does not prove, that the published figures come from the code.')
fsub(4,'which in the single peripheral condition can give more than six folds.','which in the single peripheral condition gives 7 to 11 folds, and puts 2 to 10 of the 12 sequence numbers in both halves.')
fsub(5,'and the common share over all time points is not larger there.','and the common share over all time points is not larger there unless the R2 expected from noise is subtracted.')
# verification round
rep=open('transcripts/robinson-2025/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|not_reproduced|blocked)( \(fragile\))? \| (.+) \|$',rep,re.M)
assert [r[0] for r in rows]==[o['claim'] for o in rec['outcomes']],len(rows)
halves="Outcome kept, disagreement recorded. The rule for disagreeing halves was in the conclusions, which the verifier did not have; it now stands at the head of the section (problem 5). Halves of odd and even sequence numbers decide for every claim on split halves, because the Methods say sixfold and a new table shows that the code's halves give 7 to 11 folds with single stimuli. The rule was set after both sets of results had been seen. "
unit="Outcome kept, disagreement recorded. The criterion names make_neural_rdms.m as support for the group mean RDM, which is adopted as an assumption and now stated at the head of the section. "
RESP={
'fig3a-dual-left-hemisphere':"No change of outcome. The distance of every draw and variant from Table 1 is now printed, and the conclusion, the summary and finding 4 state that all 96 repeats match the paper more closely (problem 1).",
'figs7s8-faces-words-right-numerically-stronger':"No change of outcome. The variants with all 96 repeats and with an even draw were added for words alone (problem 8); all 96 repeats would reproduce the claim.",
'table1-dual-peak-times':"No change of outcome. The conclusion already gave the draws; the result with all 96 repeats was added, and the summary lists every outcome that depends on the draw (problem 2).",
'table1-onsets-contra-before-ipsi':"No change of outcome. The partial result with all 96 repeats was added to the conclusion, and the summary lists the outcome among those that depend on the draw (problem 2).",
'fig4-interference-after-150ms':"No change of outcome. The conclusion now says that four of five draws are partial and gives the onsets with the even draw and all 96 repeats (problem 2).",
'fig2c-single-right-stronger-ipsi':"No change of outcome. The summary lists it among the outcomes that depend on the draw (problem 2).",
'fig5b-highest-correlations-contra-earlier':"Outcome kept, disagreement recorded. The top 1% is adopted as an assumption because it is the paper's own definition in Figure S11 and the legend of Figure 5B speaks of the highest correlations in the plural. The single highest value is one pair of times among 810,000 and moves from draw to draw. It stays shown.",
'fig5c-contra-times-earlier':halves+"With them both readings of the criterion hold at draw 0. The conclusion now says that the medians are partial in all five draws of the code's halves.",
'fig5d-single-delay-asymmetry':halves+"Applied alike, it gives not reproduced here, and the notes show that the code's procedure with all 96 repeats recovers nearly the printed delays.",
'figs10-objects-only-asymmetry':halves+"Applied alike, it gives not reproduced here. The result with the code's halves stays in the notes.",
'fig8b-ipsi-reflects-behavior':"No change of outcome. The rule for disagreeing halves is now stated at the head of the section (problem 5).",
'fig8b-ipsi-tasks-similar':"No change of outcome. The rule for disagreeing halves is now stated at the head of the section (problem 5).",
'fig8b-ipsi-concept-more-reliable':halves+"The 12-fold RDMs are a variant in the claims file and do not decide. The notes say that the order is not stable and that the data do not support a firm difference between the tasks.",
'fig8b-contra-image-above-concept':"No change of outcome. The lines of stats_neuralbehaviouralcorr.m and bayesfactor_R_wrapper.m behind the 40-value variant are now quoted in the cell.",
'figs13-image-task-right-advantage':"Outcome kept, disagreement recorded. Contralateral stimuli are adopted as an assumption, because the Supplementary Text on Figure S13 states its image task result for contralateral stimuli. That passage compares the tasks and not the hemispheres, so the support is modest. With both kinds of stimuli the sustained rule gives a partial result, which stays shown.",
'fig8c-concept-unique-contra-only':unit+"The ipsilateral points per participant stay shown, and finding 6 asks the authors which unit was used.",
'fig8c-common-share-larger-ipsi':unit+"A variant with the R2 expected from noise subtracted was added (problem 4). At draw 0 the ipsilateral share is then larger under every combination, per participant by 1 to 3 points only.",
'figs2-searchlight-contralateral':"No change of outcome. The neighbors of all 64 electrodes are now printed.",
'figs3s4-larger-clusters':"No change of outcome. The variant with all 96 repeats was added (problem 8) and agrees.",
'figs5-frontal-minimal-decoding':"No change of outcome. The variant with all 96 repeats was added (problem 8); it reproduces the claim for single and dual stimuli.",
'figs14-right-handers-same':"No change of outcome. The notebook now checks the order of participants.tsv and prints the right-handed participants (problem 7).",
'fig7-task-model-asymmetry':"No change of outcome. The check is relabeled as using the two decimals of the Results, and one with the three decimals of Table S1 was added, which gives 20.98 (problem 9).",
}
res=[]
for cl,out,frag,why in rows:
    ag=out==O[cl]['outcome']; assert ag or 'disagreement recorded' in RESP[cl],cl
    res.append(dict(claim=cl,agrees=ag,outcome=out,reason=('Fragile. ' if frag else '')+why,response=RESP.get(cl,'No change.')))
print('agrees',sum(x['agrees'] for x in res),'of',len(res))
rec['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested helpers on synthetic data and checked the archive's file list. Its report is transcripts/robinson-2025/verifier-1-report.md; the cell numbers in the reasons are those of that stripped notebook, and B1 and B4 are problems 1 and 4 of the report. It found no misreading in the claims file, so no question was asked of a reader. Other points of the report. The notebook's header now says which claim's seed each family of draws takes, and the text on the commonality seed is corrected (problem 3); the claims were not given a decoding each, because one draw takes most of the run's cost. The channel order is now compared with the CSD montage, and the CSD epochs with the authors' epoched file in all 20 participants (problem 6 and section C); they agree. The raw check now covers three stretches of 40 s, and the 5 SD kurtosis rule on the whole raw recording gives exactly the interpolated channels in all 20 participants (problem 10). Folds and trials per half are printed for every participant. The images of Figures 5D and 8C are not among the materials and were not compared.",
 results=res)]
order=['schema_version','id','datasets','paper','date','entry','provenance','inputs','outcomes','findings','verifications']
open(R,'w').write(dump({k:rec[k] for k in order}))
# summary
C={c['id']:c for c in nb['cells']}; s=''.join(C['c178']['source'])
def ss(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
ss("### How the analysis differs from the paper's\n","""### Outcomes that change with the random draw

Draw 0 decides, whatever the other four give. For four claims draw 0 is in the minority, so their outcomes are weakly supported: `fig4-interference-after-150ms` (reproduced in 1 of 5 draws), `table1-dual-peak-times` (2 of 5), `table1-onsets-contra-before-ipsi` (2 of 5) and `figs7s8-faces-words-right-numerically-stronger` (partial at draw 0, reproduced in 3 of 5).

- `fig3a-dual-left-hemisphere` is partial in 4 of 5 draws.
- `fig2b-single-right-hemisphere`, `table1-single-peak-times`, `fig2c-single-right-stronger-ipsi`, `fig3b-dual-right-hemisphere` and `fig8c-concept-unique-contra-only` are reproduced in 4 of 5.
- `figs5-frontal-minimal-decoding` and `fig8b-ipsi-concept-more-reliable` are reproduced in 3 of 5 (the second by BF > 3; by BF > 10 in 4).
- `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier`, `fig5c-contra-times-earlier` and `fig8c-common-variance-both` are reproduced in all five by the adopted or first reading, and change in some draws under another.

### How the analysis differs from the paper's
""")
ss("and the code's choice is shown as a variant for the decoding and the correlations across hemispheres.","and the code's choice is shown as a variant for the decoding and the correlations across hemispheres. All 96 repeats match Table 1 more closely than any draw of 48 (all onsets within 1 ms, all peak accuracies within 0.12 points), which suggests, and does not prove, that the published figures kept them. With all 96, `fig3a-dual-left-hemisphere` is reproduced and `table1-onsets-contra-before-ipsi` is partial.")
ss("Halves of odd and even sequence numbers follow the Methods' six folds.","Halves of odd and even sequence numbers follow the Methods' six folds and decide wherever the two differ, a rule set after both results had been seen; the code's halves give 7 to 11 folds with single stimuli.")
ss("- Jackknife intervals","- Most claims share their random draws with others and do not have one each (see the header).\n- Jackknife intervals")
ss("In the 40 s compared, every channel that was not interpolated matches the raw recording.","In the three stretches of 40 s compared, every channel that was not interpolated matches the raw recording. The interpolated channels are those the 5 SD kurtosis rule picks, and the CSD epochs match the authors' own file.")
C['c178']['source']=s.splitlines(True)
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
m=open(M).read()
def mm(a,b):
    global m
    assert m.count(a)==1,a; m=m.replace(a,b)
mm("the authors' preprocessed files match the raw recordings on every channel that was not interpolated;","the authors' preprocessed files match the raw recordings on every channel that was not interpolated; the interpolated channels are those the paper's kurtosis rule picks; the current source density epochs match the authors' own;")
mm("The triplet judgments of","""Two choices matter most. The Methods analyze 48 randomly drawn repeats of each word and the code all 96. The entry follows the Methods, but all 96 match the paper's Table 1 more closely, and 16 outcomes change with the draw. For four of them (`fig4-interference-after-150ms`, `table1-dual-peak-times`, `table1-onsets-contra-before-ipsi`, `figs7s8-faces-words-right-numerically-stronger`) most other draws give a different outcome from the one recorded. The Methods and the code also split the data into halves differently. The Methods' halves decide, and the two claims not reproduced depend on that.

The triplet judgments of""")
mm('It takes about 45 minutes, most of it decoding, and streams about 13 GB.','It takes about 45 minutes, most of it decoding, and streams about 24 GB.')
open(M,'w').write(m)
E
cp attempts/robinson-2025-01.yaml $TMPDIR/rec0.yaml; cp entries/robinson-2025/README.md $TMPDIR/rm0.md; cp entries/robinson-2025/reproduce_robinson_2025.ipynb $TMPDIR/nb1.ipynb; python $TMPDIR/text.py
```

```
roundtrip identical True
45 x The notebook compares 40 s of each file with the r
6 x The code's halves, alternate sequences in presenta
4 x The permutations and the word draw both change wit
1 x and the top 1% is adopted because it is the paper'
2 x as make_neural_rdms.m builds group mean contralate
agrees 41 of 49
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ['TMPDIR']+'/text.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("Neither variant has a sustained difference for words.","Neither variant has a sustained advantage of the right cluster for words.")
r("the claims were not given a decoding each, because one draw takes most of the run's cost.","the claims were not given a draw each, because many of them read the same table and figures of one decoding, and because new seeds after the results were seen would draw the outcomes again.")
open(p,'w').write(s)
E
cp $TMPDIR/rec0.yaml attempts/robinson-2025-01.yaml; cp $TMPDIR/rm0.md entries/robinson-2025/README.md; cp $TMPDIR/nb1.ipynb entries/robinson-2025/reproduce_robinson_2025.ipynb; python $TMPDIR/text.py | tail -1
git diff attempts entries -- ':!*.lock.txt' | grep '^+' | grep -n -i -E "—|\brather\b"; python tools/entry.py check entries/robinson-2025 2>&1 | tail -8; date -u
```

**Agent calls Bash**

```bash
cd  rm -f $TMPDIR/D.pkl; time python tools/entry.py all entries/robinson-2025 2>&1 | tail -15; date -u
```

```
agrees 41 of 49
fatal: bad revision 'attempts'
0 error(s)
Tue Dec 29 23:04:40 UTC 2026
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent calls Bash**

```bash
cd  date -u; ps aux --sort=-%cpu | head -6 | cut -c1-150; free -g | head -2; ls -la executed/robinson-2025
cat > $TMPDIR/prof.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numba as nb, numpy as np, time, threading, collections
g=np.random.default_rng(0); y=np.repeat(np.arange(36),48); f=g.integers(0,12,len(y)); X=g.normal(size=(len(y),13,900)).astype(np.float32)
Xs=g.normal(size=(len(y),64,33)).astype(np.float32); nbi=np.arange(256).reshape(64,4)%64; cont=g.normal(size=(64,1_000_000)).astype(np.float32); op=g.normal(size=(64,64)); on=g.integers(2000,900000,len(y))
raw=g.normal(size=(600_000,63)).astype(np.float32)
def tm(n,fn): 
    t=time.time(); [fn() for _ in range(n)]; return round((time.time()-t)/n,2)
nb.set_num_threads(3); H.decode(X[:,:6],y,f,1); H.decode(X,y,f,1)
S=dict(dec6=(4,lambda:H.decode(X[:,:6],y,f,1)),dec13=(2,lambda:H.decode(X,y,f,1)),search=(2,lambda:H.searchlight(Xs,y,f,nbi,g)),epoch=(1,lambda:H.epoch(cont,on,op,list(range(38)))))
print('alone',{k:tm(*v) for k,v in S.items()},flush=True)
stop=[0]
def bg():
    while not stop[0]: H.kurtosis_rule(raw)
t=threading.Thread(target=bg); t.start(); print('loader',{k:tm(*v) for k,v in S.items()}); stop[0]=1; t.join()
E
timeout 100 $TMPDIR/dev/bin/python $TMPDIR/prof.py & sleep 1; wait; env | grep -i thread; grep -n "THREAD\|timeout\|max_minutes" tools/entry.py | head
```

```
Wed Dec 30 00:04:51 UTC 2026
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 33.3  0.0  10628  6316 ?        S    00:04   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         5  0.0  0.0   9964  4104 ?        R    00:04   0:00 ps aux --sort=-%cpu
runner         6  0.0  0.0  17596  7592 ?        S    00:04   0:00 head -6
runner         7  0.0  0.0  17536  7440 ?        S    00:04   0:00 cut -c1-150
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
total 1512
drwxr-xr-x 3 runner runner    4096 Dec 29 23:04 .
drwxr-xr-x 3 runner runner    4096 Dec 29 21:37 ..
drwxr-xr-x 5 runner runner    4096 Dec 29 23:04 .venv
-rw-r--r-- 1 runner runner 1529892 Dec 29 20:59 reproduce_robinson_2025.ipynb
-rw-r--r-- 1 runner runner     175 Dec 29 20:59 result.json
alone {'dec6': 0.2, 'dec13': 0.73, 'search': 0.7, 'epoch': 0.27}
loader {'dec6': 0.26, 'dec13': 0.96, 'search': 0.75, 'epoch': 0.84}
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 6 more lines not kept]
```

**Agent**

The individual stages are fine, so the cost has to be in how they combine. I'm timing the real loop on two participants, splitting out loader wait, decoding and searchlight.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/two.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, time, collections, threading
acc=collections.defaultdict(float); cnt=collections.Counter()
def wrap(n):
    f=getattr(H,n)
    def g(*a,**k):
        t=time.time(); r=f(*a,**k); key=n+('' if n!='decode' else str(a[0].shape[1])+('h' if a[0].shape[0]<1200 else '')); acc[key]+=time.time()-t; cnt[key]+=1; return r
    setattr(H,n,g)
for n in ('decode','searchlight','epoch','load_and_check','read_continuous','kurtosis_rule','compare_csd','eeglab_filters','read_file','participant'): wrap(n)
def rep(m): print(m,{k:(round(v),cnt[k]) for k,v in acc.items()},flush=True); acc.clear(); cnt.clear()
H.run_all(H.list_files(),[1,2,3],log=rep)
E
timeout 290 $TMPDIR/dev/bin/python $TMPDIR/two.py; date -u
```

```
sub-01 done, 226 s {'read_file': (44, 6), 'read_continuous': (24, 2), 'eeglab_filters': (1, 6), 'kurtosis_rule': (3, 2), 'compare_csd': (10, 2), 'load_and_check': (60, 2), 'epoch': (1, 16), 'decode6': (58, 104), 'decode6h': (24, 192), 'decode13': (91, 48), 'searchlight': (19, 20), 'participant': (198, 1)}
Wed Dec 30 00:10:26 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/lay.py <<'E'
import sys; sys.path.insert(0,'entries/robinson-2025')
import hemifield as H, numba as nb, numpy as np, time
g=np.random.default_rng(0); y=np.repeat(np.arange(36),48); f=g.integers(0,12,len(y))
B=(g.normal(size=(len(y),38,900))*20+np.sin(np.arange(900)/50)*y[:,None,None]*.3).astype(np.float32); nb.set_num_threads(3)
for F in (6,13):
    X=B[:,list(range(3,3+F))]; Z=np.ascontiguousarray(X); print(F,'flags C',X.flags.c_contiguous,(X-X.mean(0,dtype=np.float64)).flags.c_contiguous)
    H.decode(X,y,f,5); H.decode(Z,y,f,5)
    t=time.time(); a=H.decode(X,y,f,5); t1=time.time()-t; t=time.time(); b=H.decode(Z,y,f,5); t2=time.time()-t
    print(F,round(t1,2),'->',round(t2,2),'s; counts identical',(a[0]==b[0]).all(),'differing',int((a[0]!=b[0]).sum()),'of',a[0].size)
E
timeout 100 $TMPDIR/dev/bin/python $TMPDIR/lay.py
```

```
6 flags C False False
6 0.33 -> 0.19 s; counts identical True differing 0 of 567000
13 flags C False False
13 1.19 -> 0.73 s; counts identical True differing 0 of 567000
```

**Agent**

The contiguous copy is 1.7 times faster with zero of 567,000 counts changed. I'm applying it and confirming on two real participants before committing to the full run.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='entries/robinson-2025/hemifield.py'; s=open(p).read()
a='''    X = (X / X.std()).astype(np.float32)          # shift and overall scale do not change an LDA prediction
'''
assert s.count(a)==1
s=s.replace(a,'''    X = np.ascontiguousarray(X / X.std(), np.float32)   # shift and overall scale do not change an LDA prediction
'''); open(p,'w').write(s)
E
sed -i 's/\[1,2,3\],log/[1,2],log/' $TMPDIR/two.py; timeout 280 $TMPDIR/dev/bin/python $TMPDIR/two.py; date -u
```

```
sub-01 done, 160 s {'read_file': (44, 6), 'read_continuous': (25, 2), 'eeglab_filters': (2, 6), 'kurtosis_rule': (3, 2), 'compare_csd': (10, 2), 'load_and_check': (59, 2), 'epoch': (1, 16), 'decode6': (41, 104), 'decode6h': (25, 192), 'decode13': (41, 48), 'searchlight': (19, 20), 'participant': (131, 1)}
sub-02 done, 272 s {'read_file': (1, 1), 'epoch': (1, 16), 'decode6': (24, 104), 'decode6h': (23, 192), 'decode13': (41, 48), 'searchlight': (19, 20), 'participant': (112, 1)}
Wed Dec 30 00:15:57 UTC 2026
[This command modified 1 file you've previously read: entries/robinson-2025/hemifield.py. Call Read before editing.]
```

**Agent**

Down to 112 s per participant from about 157, so I estimate roughly 45 minutes, inside the limit. Starting the official clean-environment run with a tool timeout that covers it.

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/robinson-2025 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-robinson-2025 in executed/robinson-2025/.venv/share/jupyter/kernels/registry-robinson-2025
0 error(s)
pass  reproduce_robinson_2025.ipynb  (2612 s)

real	43m48.909s
user	97m5.320s
sys	6m53.901s
Wed Dec 30 00:59:50 UTC 2026
```

**Agent**

The clean run passed in 43.5 minutes. Now I'm checking its outputs against the numbers in the text, and running the checks on the record.

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,os,yaml,re
new={}
for c in ('\n'+open(os.environ['TMPDIR']+'/dev_out.txt').read()).split('\n===== ')[1:]:
    h,b=c.split('\n',1); new[h.split(' ')[0]]=[l.strip() for l in b.split('\n') if l.strip()]
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb')); n=0;err=0;con=0
rec=yaml.safe_load(open('attempts/robinson-2025-01.yaml')); O={o['claim']:o for o in rec['outcomes']}
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    err+=any(o['output_type']=='error' for o in c['outputs'])
    out=[l.strip() for o in c['outputs'] if 'text' in o for l in ''.join(o['text']).split('\n') if l.strip()]; n+=len(out)
    d=[l for l in out if l not in new[c['id']] and 'done,' not in l]
    if d: print('DIFF',c['id'],len(d),d[:2])
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'):
            txt=''.join(nb['cells'][i+1]['source']); o=O[t[6:]]; h=txt.split('**')[1].replace('Result: ','').strip('.').replace(' ','_')
            assert h==o['outcome'],(t,h); assert ' '.join(txt.split('**',2)[2].split())==' '.join(o['notes'].split()),t; con+=1
print(n,'output lines compared; errors',err,'; conclusions equal to record notes and outcomes',con)
from jsonschema import Draft202012Validator as V
print('schema errors',[e.message for e in V(json.load(open('schemas/attempt.schema.json'))).iter_errors(json.loads(json.dumps(rec,default=str)))])
v=rec['verifications'][0]; print(len(v['results']),[ (r['claim'],r['outcome']) for r in v['results'] if not r['agrees']])
E
python tools/entry.py check entries/robinson-2025 | tail -3; python tools/entry.py handover entries/robinson-2025 | tail -2
git diff -- attempts/robinson-2025-01.yaml entries/robinson-2025/README.md entries/robinson-2025/reproduce_robinson_2025.ipynb entries/robinson-2025/hemifield.py | grep '^+' | grep -n -i -E "—|\brather\b"; git status --short | grep -v '^??'; date -u
```

```
1366 output lines compared; errors 0 ; conclusions equal to record notes and outcomes 49
schema errors []
49 [('fig5b-highest-correlations-contra-earlier', 'partially_reproduced'), ('fig5c-contra-times-earlier', 'partially_reproduced'), ('fig5d-single-delay-asymmetry', 'partially_reproduced'), ('figs10-objects-only-asymmetry', 'partially_reproduced'), ('fig8b-ipsi-concept-more-reliable', 'partially_reproduced'), ('figs13-image-task-right-advantage', 'partially_reproduced'), ('fig8c-concept-unique-contra-only', 'partially_reproduced'), ('fig8c-common-share-larger-ipsi', 'partially_reproduced')]
0 error(s)
wrote executed/robinson-2025/handover
 M attempts/robinson-2025-01.yaml
 M entries/robinson-2025/README.md
 M entries/robinson-2025/entry.yaml
 M entries/robinson-2025/hemifield.py
 M entries/robinson-2025/reproduce_robinson_2025.ipynb
 M entries/robinson-2025/requirements.in
 M entries/robinson-2025/requirements.lock.txt
 M tools/runner/chain.sh
Wed Dec 30 01:00:44 UTC 2026
```

**Agent**

Round 1 is answered and no outcome changed: 45 claims are reproduced, 2 partially reproduced, 2 not reproduced and none blocked. The clean run passed in 43.5 minutes. The entry check gives 0 errors, and every earlier claim number came out the same.

## Outcomes
The verifier agreed on 41 of 49 claims. It would give `partially_reproduced` for the other 8, where two readings of the method disagree. I kept all 8 and recorded each disagreement with my reason.

| Claims | Why I kept the outcome |
|---|---|
| `fig5c-contra-times-earlier`, `fig5d-single-delay-asymmetry`, `figs10-objects-only-asymmetry`, `fig8b-ipsi-concept-more-reliable` | The Methods' split halves decide for all claims alike. The Methods say sixfold; the code's halves give 7 to 11 folds with single stimuli. |
| `fig8c-concept-unique-contra-only`, `fig8c-common-share-larger-ipsi` | The regression uses the group mean RDM, which the claims file supports. |
| `fig5b-highest-correlations-contra-earlier` | The top 1% is the paper's own definition, in Figure S11. |
| `figs13-image-task-right-advantage` | Contralateral stimuli are assumed; the record says this support is modest. |

The split-halves rule was set after both sets of results had been seen, and the notebook says so.

## Added or corrected
- **Word repeats:** keeping all 96 brings every Table 1 onset within 1 ms of the paper, closer than any draw of 48. The text now says this suggests, but does not prove, that the published figures kept all 96.
- **Random draws:** the summary lists all 16 outcomes that change with the draw. For four of them, most other draws give a different outcome from the recorded one.
- **Seeds:** the header now says which claim's seed each draw uses.
- **Noise in the common variance:** with it subtracted, the ipsilateral share is larger under every reading at draw 0, though only by 1 to 3 points per participant.
- **Data checks, all 20 participants:** channel order matches the CSD montage, CSD epochs match the authors' file, and the kurtosis rule gives exactly the interpolated channels.
- **Other outputs:** I added the missing all-96 variants, fold counts, the full neighbor list, the participant order check and quoted code lines. The Table S1 label is corrected.
- **Speed:** the new checks first pushed the run to about an hour, so I sped up the decoder. Its results are identical.

## Not done
- **Separate draws per claim:** claims still share draws. New seeds after seeing the results would amount to drawing the outcomes again.
- **Figures 5D and 8C:** not compared, because their images are not in the materials.
- **Reader questions:** none, as the verifier found no misreading in the claims file.

Nothing is committed or pushed. `tools/runner/chain.sh` was already modified before I started, and I left it alone.

## End of run

56 turns, 203 minutes, $8.19 at API prices, result: success.
