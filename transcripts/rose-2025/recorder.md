# rose-2025 · recorder · run 51955510686

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py rose-2025; ls -la transcripts/rose-2025 summaries | head -60; wc attempts/rose-2025-01.yaml claims/rose-2025.yaml; grep -n -B3 -A25 ds006366 targets/dandisets.json; cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/b9clfkbgi.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/rose-2025.yaml
```

**Agent calls Bash**

```bash
cat attempts/rose-2025-01.yaml
```

**Agent calls Bash**

```bash
cd transcripts/rose-2025 && for f in *report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (48.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/boyy9ev22.txt

Preview (first 2KB):
# Claims for Rose et al. (2025), Sleep Advances 6(2), zpaf025, tested on OPENNEURO:ds006366.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as JATS text from Europe PMC (PMC12163710), with
# its supplement (zpaf025_suppl_supplementary_materials.docx). Figures 2, 4, 5 and 6 and the
# formulas were read from the PDF in PubMed Central's open-data bucket. Figures S1 and S2 and
# Tables S3 and S4 are images inside the supplement's docx and were read from those images, so
# their numbers are not in the text file. Of the archive only the title and the description were
# read. No data were looked at.
#
# Code read: https://github.com/laulaurose/usleep-mouse at commit
# 4e4d5dde55627632f5816e76a40bdd683f3c19b7. It holds the trained weights of the three sleep stage
# models (models/usleep_EEG, epoch 938; models/usleep_EMG, epoch 569; models/usleep_all, epoch
# 984; the epochs match Figures S3 to S5), their hyperparameters and dataset settings, the scripts
# of Figure 2 (experiments/misclassification_EEG_v2.py and misclassification_EMG_v2.py), the
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (61.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/bydasuln9.txt

Preview (first 2KB):
schema_version: 3
id: rose-2025-01
datasets:
  - archive: openneuro
    id: ds006366
    version: 1.0.1
    doi: 10.18112/openneuro.ds006366.v1.0.1
    relation: primary
paper: doi:10.1093/sleepadvances/zpaf025
date: 2026-12-26
entry: rose-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/bq9iwze7j.txt

Preview (first 2KB):
== author-report.md
# Report: rose-2025 on OPENNEURO:ds006366 (snapshot 1.0.1)

Of the 27 claims, 2 are reproduced, 9 are partially reproduced and 16 are blocked. The entry passes its checks and a clean run, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main numbers (paper's values in brackets) |
|---|---|---|
| fig2a-emg-recall-wt | partially reproduced | wake 92.9 (96.3), NREM 86.9 (89.2), REM 43.5 (35.3), REM as NREM 53.9 (59), NREM as REM 10.4 (6.7) % |
| figs1c-emg-precision-wt | partially reproduced | 97.6 (96.7), 83.8 (85.4), REM 36.6 (45.5) % |
| fig2c-eeg-recall-wt | partially reproduced | 91.7 (94.7), 91.7 (96.1), 84.4 (77.8); REM as wake 7.4 (10.3), REM as NREM 8.2 (11.9) % |
| figs1a-eeg-precision-wt | partially reproduced | 96.2 (97.1), 92.4 (92.0), REM 57.9 (80.7) % |
| fig2-rem-hardest-stage | reproduced | REM has the lowest recall and precision for both models |
| tables4-eeg-state-of-the-art | reproduced | wake and NREM within 10% of both published models |
| fig2e-emg-amplitude-misclassified-wake | partially reproduced | direction holds in wild-type mice; no NT1 mice |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/b9clfkbgi.txt",
 "allow_large": true
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 558 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/boyy9ev22.txt",
 "allow_large": true
}
```

```
1	# Claims for Rose et al. (2025), Sleep Advances 6(2), zpaf025, tested on OPENNEURO:ds006366.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record, open access, as JATS text from Europe PMC (PMC12163710), with
6	# its supplement (zpaf025_suppl_supplementary_materials.docx). Figures 2, 4, 5 and 6 and the
7	# formulas were read from the PDF in PubMed Central's open-data bucket. Figures S1 and S2 and
8	# Tables S3 and S4 are images inside the supplement's docx and were read from those images, so
9	# their numbers are not in the text file. Of the archive only the title and the description were
10	# read. No data were looked at.
11	#
12	# Code read: https://github.com/laulaurose/usleep-mouse at commit
13	# 4e4d5dde55627632f5816e76a40bdd683f3c19b7. It holds the trained weights of the three sleep stage
14	# models (models/usleep_EEG, epoch 938; models/usleep_EMG, epoch 569; models/usleep_all, epoch
15	# 984; the epochs match Figures S3 to S5), their hyperparameters and dataset settings, the scripts
16	# of Figure 2 (experiments/misclassification_EEG_v2.py and misclassification_EMG_v2.py), the
17	# feature extraction (experiments/experiments_v2.py) and the NT1 classifier (exp_a.py). It holds no
18	# recordings, no features, no predictions, no trained NT1 classifier, no list of mice per cohort,
19	# and no script for the PCA of Figure 4A.
20	#
[... 748 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/bydasuln9.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: rose-2025-01
3	datasets:
4	  - archive: openneuro
5	    id: ds006366
6	    version: 1.0.1
7	    doi: 10.18112/openneuro.ds006366.v1.0.1
8	    relation: primary
9	paper: doi:10.1093/sleepadvances/zpaf025
10	date: 2026-12-26
11	entry: rose-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 945 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467550c2-a3f5-4be7-9504-745f053fc7b3/tool-results/bq9iwze7j.txt",
 "allow_large": true
}
```

```
1	== author-report.md
2	# Report: rose-2025 on OPENNEURO:ds006366 (snapshot 1.0.1)
3	
4	Of the 27 claims, 2 are reproduced, 9 are partially reproduced and 16 are blocked. The entry passes its checks and a clean run, and the handover package is built. Nothing is committed.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome | Main numbers (paper's values in brackets) |
9	|---|---|---|
10	| fig2a-emg-recall-wt | partially reproduced | wake 92.9 (96.3), NREM 86.9 (89.2), REM 43.5 (35.3), REM as NREM 53.9 (59), NREM as REM 10.4 (6.7) % |
11	| figs1c-emg-precision-wt | partially reproduced | 97.6 (96.7), 83.8 (85.4), REM 36.6 (45.5) % |
12	| fig2c-eeg-recall-wt | partially reproduced | 91.7 (94.7), 91.7 (96.1), 84.4 (77.8); REM as wake 7.4 (10.3), REM as NREM 8.2 (11.9) % |
13	| figs1a-eeg-precision-wt | partially reproduced | 96.2 (97.1), 92.4 (92.0), REM 57.9 (80.7) % |
14	| fig2-rem-hardest-stage | reproduced | REM has the lowest recall and precision for both models |
15	| tables4-eeg-state-of-the-art | reproduced | wake and NREM within 10% of both published models |
16	| fig2e-emg-amplitude-misclassified-wake | partially reproduced | direction holds in wild-type mice; no NT1 mice |
17	| fig2f-delta-wake-as-nrem, fig2f-delta-nrem-as-wake | partially reproduced | same |
18	| fig2g-theta-wake-as-rem-unchanged, fig2g-theta-nrem-rem-misclassified | partially reproduced | same |
19	| fig2b, fig2d, fig3 (4 claims), fig4 (3), fig5b (3), tables3, fig6b, fig6ef, disc-held-out-accuracy | blocked, `data_missing` | need NT1 mice or cohorts G and H |
20	
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('6366' in str(v) for v in o.values() if not isinstance(v,(dict,list))) or '6366' in p.split('/')[-1]:
            print(p,json.dumps(o,indent=1)[:4000]); return
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -rln "ds006366\|rose-2025" --include=* . --exclude-dir=.git | head -20
cat summaries/README.md summaries/a[d-m]*.md summaries/al*.md
grep -ln "with_inputs" docs/pilot-notes/*.md | head -60 | xargs grep -l -i "every claim\|all claims\|All .* claims" | head
cat questions/rose-2025.yaml; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
grep: ./.bashrc: Permission denied
grep: ./.idea: Permission denied
grep: ./.bash_profile: Permission denied
grep: ./.vscode: Permission denied
grep: ./.profile: Permission denied
grep: ./scripts: Permission denied
grep: ./.gitconfig: Permission denied
grep: ./.zprofile: Permission denied
grep: ./.zshrc: Permission denied
grep: ./.mcp.json: Permission denied
grep: ./.ripgreprc: Permission denied
./entries/rose-2025/README.md
./entries/rose-2025/entry.yaml
./entries/rose-2025/mouse_sleep.py
./entries/rose-2025/reproduce_rose_2025.ipynb
./questions/rose-2025.yaml
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds006366.yaml
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B8 -A30 "ds006366" targets/openneuro.json | head -80; grep -c catalystneuro targets/openneuro.json targets/dandisets.json
for f in docs/pilot-notes/{dalley-2026,feyerabend-2026,jepma-2016,fontenele-2024,howard-2022}-01.md; do echo "== $f"; sed -n 3,14p $f; done; grep -rln "0 (+[0-9]*) | 0 (+[0-9]*) | 0 " README.md; grep -rh -A5 -i "every claim also uses\|all .* also use" docs/pilot-notes | head -40
```

```
2454-     "preprint": false,
2455-     "pmid": "34441371",
2456-     "pmcid": "PMC8391578"
2457-    }
2458-   ],
2459-   "catalystneuro": []
2460-  },
2461-  {
2462:   "id": "ds006366",
2463-   "name": "Mouse Sleep Staging Validation dataset (MSSV)",
2464:   "url": "https://openneuro.org/datasets/ds006366/versions/1.0.1",
2465:   "doi": "10.18112/openneuro.ds006366.v1.0.1",
2466-   "published_version": "1.0.1",
2467-   "git_commit": "f361a9918f4529eda48830fca002b90edd7f058b",
2468-   "versions": 2,
2469-   "latest": true,
2470-   "published": "2025-09-05",
2471-   "license": "CC0",
2472-   "bids_version": "1.10.0",
2473-   "modalities": [
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2495,2530p targets/openneuro.json
cat > docs/pilot-notes/rose-2025-01.md <<'E'
# rose-2025, Rose et al. 2025

No claim rests on the dataset alone: all 27 claims also use the sleep stage
models published in the paper's code repository (`with_inputs`) and are counted
apart, with two reproduced, nine partially reproduced and 16 blocked, all 16 for
missing data; none is not reproduced. All 11 tested outcomes rest on an
assumption, that the 32 wild-type mice of laboratory 3 (53 recordings) stand for
the 11 held-out mice of cohort F, which the dataset does not mark; most of the
32 trained the models, so nothing here is a held-out test. The first
verification round agreed with all 27 outcomes and so did the second, and
nothing was proposed after it, so there was no third round. It pins version
1.0.1. The paper, Rose et al. (Sleep Advances 6(2), zpaf025), scores
wakefulness, NREM and REM sleep in mice with one model on EEG (UsleepEEG) and
one on EMG (UsleepEMG), and trains a classifier on features of the two hypnograms
that tells narcolepsy type 1 (NT1) from wild-type mice with an accuracy of 0.97.
The claims on sleep staging in wild-type mice could be tested; those on the NT1
classifier, on misclassification in NT1 mice against wild-type mice, on
cataplexy and delta attacks and on the held-out cohorts G and H could not. The
claims were written from the version of record, its supplement and the paper's
code, and the network was rewritten from the class of utime 1.1.7, as the 1.1.8
the code names is not on PyPI; on one recording the rewrite gives the same stage
as the original class in all 3,597 epochs, once one layer of the class is given
the width of the published weights. REM sleep has the lowest recall and
precision for both models (`fig2-rem-hardest-stage`), and UsleepEEG is within
10% of SPINDLE and the model of Grieger et al. for wakefulness and NREM sleep
(`tables4-eeg-state-of-the-art`), which the record calls weak evidence. The four
recall and precision claims are partial. UsleepEMG finds 92.9% of wakefulness,
86.9% of NREM sleep and 43.5% of REM sleep, against 96.3, 89.2 and 35.3%, and
its REM sleep precision is 36.6% against 45.5%. UsleepEEG has all three recalls
within tolerance (91.7, 91.7 and 84.4%) but calls less REM sleep wakefulness or
NREM sleep than the paper, and its REM sleep precision is 57.9% against 80.7%.
The five claims on EMG amplitude and on delta and theta power in misclassified
epochs hold in wild-type mice and are partial because the criteria also ask for
NT1 mice; for theta power in wakefulness called REM sleep the data support
little difference and do not show that there is none. Three outcomes are
fragile. `figs1c-emg-precision-wt` would be reproduced with the preprocessing
order of `psg_utils`, the package the supplement lists, which filters before it
clips and scales (REM sleep precision 49.0%), where the claims file fixes the
order of the Methods; `figs1a-eeg-precision-wt` has all values within tolerance
without the three recordings with a poor EEG2; and `fig2c-eeg-recall-wt` would
be not reproduced without them (REM sleep recall 86.6% against a limit of
85.58%). Round 1 found the matter of the preprocessing order, that training mice
can inflate the results, that the two recordings of sub-045 supply 18,156 of the
32,544 epochs wrongly called REM sleep, and that the theta test ignored pairing
within recordings; in reply the network comparison, a paired interval and
further variants were added, the conclusions were reworded, and the order went
to a reader in `questions/rose-2025.yaml`. Round 2 found that the fragility of
`fig2c-eeg-recall-wt` was not stated, that sub-040 run 1 might be a further poor
recording, which was confirmed, and sentences the outputs did not support, among
them that the recordings do not single out 11 mice, when exactly 11 have two
recordings of 24 h; these were corrected. The author's work ran from about 11:03
to 11:46 UTC, and the notebook ran in 10.4 minutes at first and about 7 minutes
at the end. Only small errors in the author's development scripts failed, all
fixed.

The dataset holds only wild-type mice of laboratories 1 to 5: the 19 NT1 (DTA)
mice of cohort F, with their cataplexy and delta attack labels, and cohorts G
and H are not in it, which blocks 16 of the 27 claims (major). Nothing says
which of the 32 mice of laboratory 3 are cohort F, held out from training, and
which are cohort C, which trained the models, and the table that links subjects
to the original directories, `bids_matching_table.csv`, is named in the
dataset's scripts but not deposited, so the published models cannot be tested on
held-out mice (major). The EEG channels are named EEG1 to EEG4 with no electrode
position (major). The start times in the EDF headers are those of writing the
files (17 June and 21 August 2025), and no file gives the time of day or when
lights were on (major). Some recordings of laboratory 3 have a poor channel that
no file mentions: EEG2 of sub-045 (both runs) is about 190 microvolts in
wakefulness against 45 to 55 in three reference recordings, EEG2 of sub-040 run
1 is of the same kind, less strongly, EEG2 of sub-066 is weak, EEG1 of sub-050
run 2 is nearly flat, and the EMG of five recordings hardly falls from
wakefulness to NREM sleep (minor). The dataset has 92 mice where the paper's
Table 1 gives 94 wild-type mice in cohorts A to F, with 32 and not 34 in
laboratory 3, 27 and not 28 in laboratory 4, and 6 and not 5 in laboratory 5
(minor). The last epoch of all 148 events files has a duration of 3 s where the
epochs are 4 s (minor). Four questions are put to the paper's authors: which
subjects of laboratory 3 are the 11 of cohort F, in which order the signals were
filtered, clipped and scaled for the published models, whether EEG2 is the
frontal or the parietal electrode and is the channel of that name in the
dataset, and which recording is the "12" that the scripts skip and why.

The author's points on the protocol: the claims file fixes the preprocessing
order of the Methods where the software the paper lists uses another, and the
claims file was followed with the other order as a variant; it does not say how
to treat a held-out test set that can only be replaced by one containing
training data, and the outcomes were marked `assumed` with random sets of 11
mice as a sensitivity check; it has no general rule for claims on two groups
when only one is in the dataset, and the criteria's "at most partially
reproduced" was used; `openneuro.md` asks for each file's `id` in the notebook
header, and with 106 files they are printed in the data check; it does not say
how to load a binary input held in a repository, and the weights were read into
memory at the pinned commit; and it has no set place for checks made outside the
notebook, and the comparison of the rewritten network with the original class on
random input was noted in the README.
E
cat > summaries/rose-2025-01.md <<'E'
The paper's main result, a classifier that tells narcoleptic (NT1) from wild-type mice using automatic sleep staging, could not be tested, because the dataset holds only wild-type mice. The staging models behind it held up in part: the EEG model recovered wakefulness, NREM and REM sleep about as well as reported, and REM sleep was the hardest stage for both models. REM sleep precision was lower than reported, 57.9% against 80.7% for the EEG model, mostly because of one mouse with a poor EEG channel. The dataset does not mark the held-out mice, so most mice tested here had trained the models. EMG and EEG power in misclassified epochs differed as described, in wild-type mice only.
E
wc -w summaries/rose-2025-01.md; awk 'length>80' docs/pilot-notes/rose-2025-01.md; grep -n "rather\|—\|\*\*" docs/pilot-notes/rose-2025-01.md summaries/rose-2025-01.md; git status --short docs summaries
```

```
]
   },
   "events": 148,
   "derivatives": [],
   "layout": {
    "CHANGES": {
     "files": 1,
     "size": 118
    },
    "README.md": {
     "files": 1,
     "size": 1511
    },
    "channels.tsv": {
     "files": 92,
     "size": 4383
    },
    "dataset_description.json": {
     "files": 1,
     "size": 1296
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t['id']=='ds006366': print('catalystneuro:',t.get('catalystneuro','ABSENT'))
p='docs/pilot-notes/rose-2025-01.md'
s=open(p).read()
a="""one on EMG (UsleepEMG), and trains a classifier on features of the two hypnograms
that tells narcolepsy type 1 (NT1) from wild-type mice with an accuracy of 0.97.
"""
assert a in s
s=s.replace(a,"""one on EMG (UsleepEMG), and trains a classifier on features of the two
hypnograms that tells narcolepsy type 1 (NT1) from wild-type mice with an
accuracy of 0.97.
""")
open(p,'w').write(s)
E
cat > summaries/rose-2025-01.md <<'E'
The paper's main result, a classifier that tells narcoleptic (NT1) from wild-type mice using automatic sleep staging, could not be tested, because the dataset holds only wild-type mice. The staging models behind it held up in part: the EEG model recovered all three stages about as well as reported, and the EMG model separated wakefulness from sleep but often called REM sleep NREM sleep. The EEG model's REM sleep precision was lower than reported, 57.9% against 80.7%, largely because of one mouse with a poor EEG channel. The dataset does not mark the held-out mice, so most mice tested had trained the models. EMG and EEG power in misclassified epochs behaved as described, in wild-type mice only.
E
wc -w summaries/rose-2025-01.md; awk 'length>80' docs/pilot-notes/rose-2025-01.md; git status --short docs summaries; cat docs/pilot-notes/rose-2025-01.md
```

```
catalystneuro: []
117 summaries/rose-2025-01.md
?? docs/pilot-notes/rose-2025-01.md
?? summaries/rose-2025-01.md
# rose-2025, Rose et al. 2025

No claim rests on the dataset alone: all 27 claims also use the sleep stage
models published in the paper's code repository (`with_inputs`) and are counted
apart, with two reproduced, nine partially reproduced and 16 blocked, all 16 for
missing data; none is not reproduced. All 11 tested outcomes rest on an
assumption, that the 32 wild-type mice of laboratory 3 (53 recordings) stand for
the 11 held-out mice of cohort F, which the dataset does not mark; most of the
32 trained the models, so nothing here is a held-out test. The first
verification round agreed with all 27 outcomes and so did the second, and
nothing was proposed after it, so there was no third round. It pins version
1.0.1. The paper, Rose et al. (Sleep Advances 6(2), zpaf025), scores
wakefulness, NREM and REM sleep in mice with one model on EEG (UsleepEEG) and
one on EMG (UsleepEMG), and trains a classifier on features of the two
hypnograms that tells narcolepsy type 1 (NT1) from wild-type mice with an
accuracy of 0.97.
[... 78 more lines not kept]
```

**Agent**

The dataset has no entry in `targets/dandisets.json`. I read its `catalystneuro` field in `targets/openneuro.json`, where it is empty, so the notes carry no CatalystNeuro sentence.

**`docs/pilot-notes/rose-2025-01.md`**

# rose-2025, Rose et al. 2025

No claim rests on the dataset alone: all 27 claims also use the sleep stage models published in the paper's code repository (`with_inputs`) and are counted apart, with two reproduced, nine partially reproduced and 16 blocked, all 16 for missing data; none is not reproduced. All 11 tested outcomes rest on an assumption, that the 32 wild-type mice of laboratory 3 (53 recordings) stand for the 11 held-out mice of cohort F, which the dataset does not mark; most of the 32 trained the models, so nothing here is a held-out test. The first verification round agreed with all 27 outcomes and so did the second, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Rose et al. (Sleep Advances 6(2), zpaf025), scores wakefulness, NREM and REM sleep in mice with one model on EEG (UsleepEEG) and one on EMG (UsleepEMG), and trains a classifier on features of the two hypnograms that tells narcolepsy type 1 (NT1) from wild-type mice with an accuracy of 0.97. The claims on sleep staging in wild-type mice could be tested; those on the NT1 classifier, on misclassification in NT1 mice against wild-type mice, on cataplexy and delta attacks and on the held-out cohorts G and H could not. The claims were written from the version of record, its supplement and the paper's code, and the network was rewritten from the class of utime 1.1.7, as the 1.1.8 the code names is not on PyPI; on one recording the rewrite gives the same stage as the original class in all 3,597 epochs, once one layer of the class is given the width of the published weights. REM sleep has the lowest recall and precision for both models (`fig2-rem-hardest-stage`), and UsleepEEG is within 10% of SPINDLE and the model of Grieger et al. for wakefulness and NREM sleep (`tables4-eeg-state-of-the-art`), which the record calls weak evidence. The four recall and precision claims are partial. UsleepEMG finds 92.9% of wakefulness, 86.9% of NREM sleep and 43.5% of REM sleep, against 96.3, 89.2 and 35.3%, and its REM sleep precision is 36.6% against 45.5%. UsleepEEG has all three recalls within tolerance (91.7, 91.7 and 84.4%) but calls less REM sleep wakefulness or NREM sleep than the paper, and its REM sleep precision is 57.9% against 80.7%. The five claims on EMG amplitude and on delta and theta power in misclassified epochs hold in wild-type mice and are partial because the criteria also ask for NT1 mice; for theta power in wakefulness called REM sleep the data support little difference and do not show that there is none. Three outcomes are fragile. `figs1c-emg-precision-wt` would be reproduced with the preprocessing order of `psg_utils`, the package the supplement lists, which filters before it clips and scales (REM sleep precision 49.0%), where the claims file fixes the order of the Methods; `figs1a-eeg-precision-wt` has all values within tolerance without the three recordings with a poor EEG2; and `fig2c-eeg-recall-wt` would be not reproduced without them (REM sleep recall 86.6% against a limit of 85.58%). Round 1 found the matter of the preprocessing order, that training mice can inflate the results, that the two recordings of sub-045 supply 18,156 of the 32,544 epochs wrongly called REM sleep, and that the theta test ignored pairing within recordings; in reply the network comparison, a paired interval and further variants were added, the conclusions were reworded, and the order went to a reader in `questions/rose-2025.yaml`. Round 2 found that the fragility of `fig2c-eeg-recall-wt` was not stated, that sub-040 run 1 might be a further poor recording, which was confirmed, and sentences the outputs did not support, among them that the recordings do not single out 11 mice, when exactly 11 have two recordings of 24 h; these were corrected. The author's work ran from about 11:03 to 11:46 UTC, and the notebook ran in 10.4 minutes at first and about 7 minutes at the end. Only small errors in the author's development scripts failed, all fixed.

The dataset holds only wild-type mice of laboratories 1 to 5: the 19 NT1 (DTA) mice of cohort F, with their cataplexy and delta attack labels, and cohorts G and H are not in it, which blocks 16 of the 27 claims (major). Nothing says which of the 32 mice of laboratory 3 are cohort F, held out from training, and which are cohort C, which trained the models, and the table that links subjects to the original directories, `bids_matching_table.csv`, is named in the dataset's scripts but not deposited, so the published models cannot be tested on held-out mice (major). The EEG channels are named EEG1 to EEG4 with no electrode position (major). The start times in the EDF headers are those of writing the files (17 June and 21 August 2025), and no file gives the time of day or when lights were on (major). Some recordings of laboratory 3 have a poor channel that no file mentions: EEG2 of sub-045 (both runs) is about 190 microvolts in wakefulness against 45 to 55 in three reference recordings, EEG2 of sub-040 run 1 is of the same kind, less strongly, EEG2 of sub-066 is weak, EEG1 of sub-050 run 2 is nearly flat, and the EMG of five recordings hardly falls from wakefulness to NREM sleep (minor). The dataset has 92 mice where the paper's Table 1 gives 94 wild-type mice in cohorts A to F, with 32 and not 34 in laboratory 3, 27 and not 28 in laboratory 4, and 6 and not 5 in laboratory 5 (minor). The last epoch of all 148 events files has a duration of 3 s where the epochs are 4 s (minor). Four questions are put to the paper's authors: which subjects of laboratory 3 are the 11 of cohort F, in which order the signals were filtered, clipped and scaled for the published models, whether EEG2 is the frontal or the parietal electrode and is the channel of that name in the dataset, and which recording is the "12" that the scripts skip and why.

The author's points on the protocol: the claims file fixes the preprocessing order of the Methods where the software the paper lists uses another, and the claims file was followed with the other order as a variant; it does not say how to treat a held-out test set that can only be replaced by one containing training data, and the outcomes were marked `assumed` with random sets of 11 mice as a sensitivity check; it has no general rule for claims on two groups when only one is in the dataset, and the criteria's "at most partially reproduced" was used; `openneuro.md` asks for each file's `id` in the notebook header, and with 106 files they are printed in the data check; it does not say how to load a binary input held in a repository, and the weights were read into memory at the pinned commit; and it has no set place for checks made outside the notebook, and the comparison of the rewritten network with the original class on random input was noted in the README.

**`summaries/rose-2025-01.md`**

The paper's main result, a classifier that tells narcoleptic (NT1) from wild-type mice using automatic sleep staging, could not be tested, because the dataset holds only wild-type mice. The staging models behind it held up in part: the EEG model recovered all three stages about as well as reported, and the EMG model separated wakefulness from sleep but often called REM sleep NREM sleep. The EEG model's REM sleep precision was lower than reported, 57.9% against 80.7%, largely because of one mouse with a poor EEG channel. The dataset does not mark the held-out mice, so most mice tested had trained the models. EMG and EEG power in misclassified epochs behaved as described, in wild-type mice only.

## End of run

13 turns, 1 minutes, $1.13 at API prices, result: success.
