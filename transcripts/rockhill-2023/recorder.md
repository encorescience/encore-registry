# rockhill-2023 · recorder · run 53287147813

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py rockhill-2023; ls transcripts/rockhill-2023 summaries | head -60; wc attempts/rockhill-2023-01.yaml claims/rockhill-2023.yaml transcripts/rockhill-2023/*; grep -n -B3 -A25 'ds004473' targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/rockhill-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/rockhill-2023.yaml"
}
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bfg0vgtre.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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

```
1	# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
2	# recordings extend known distributions of canonical movement-related oscillations", tested on
3	# OpenNeuro ds004473.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
8	# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
9	# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
10	# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
11	# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
12	# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
13	#
14	# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
15	# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
16	# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
17	# (1_preprocess.py), the CSP decoding (2_decoding.py), the SVM and cluster permutation analysis
18	# (3_PCA_SVM_classifier.py), all figures (4_plotting.py), shared functions (utils.py),
19	# parameters (params.py), power spectra (psds.py) and leftovers (scratch.py). Since the commit of
20	# 2022-11-29 (6d87f48), the last before 2023, the SVM and CSP scripts and params.py differ only
[... 774 more lines not kept]
```

```
1	schema_version: 3
2	id: rockhill-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004473
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds004473.v1.0.2
8	  relation: primary
9	paper: doi:10.1088/1741-2552/acae0a
10	date: '2027-01-01'
11	entry: rockhill-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1322 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bfg0vgtre.txt | head -c 19000
```

```
760 cells recorded and 485 kept against 930 and 679; the missing sessions
explain the recorded total but not the 285 fixed-distance cells, where the
authors kept 347 in the same sessions. `fig3b-roc-threshold` is a near miss: the
best threshold is -0.02, not distinguishable from 0 in a bootstrap, but the
Youden index at 0 is 86% of its peak where the criterion asks for 90%.
`fig3c-shuffle` fails in all 48 combinations under five seeds once runs are
truly cut at 16 s, which does not show that session type has no effect. The two
firing-rate claims reproduce with weak support, as the paper's test on 10
histogram bar heights has little power. Round 1 found that some outcomes hang on
a narrow choice of reading, that failures from missing sessions should be kept
apart from the others, that the shuffle conclusion needed careful wording and
that the check of the port against the authors' table left out the FIT slopes;
adding them exposed an outlier rule that removed too few runs, and once
corrected the slopes agreed in all 594 cells, against 556 before, with no
outcome changed. Round 2 found statements of the record that no output
supported, among them that the authors' published peak rates are higher than the
posted script's, which holds in 275 of 334 cells and was corrected. The author
asked a reader no questions. The author's run took about 30 minutes, and the
notebook ran in 106 s at first and 97 s at the end. GitHub's file host returned
503 errors twice and stopped one draft run, so the helper now retries and falls
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bfg0vgtre.txt
```

```
for Figure 2A, tuned anew for each
matrix; and which regions entered the tests of size and connections, and
whether they were pooled or averaged per patient.

The author's points on the protocol: seeds are set per claim, but one set of
simulations serves 23 claims, and the seed of `model-fit-mean` was used for all
of them; it does not say what to do when five full runs exceed the time limit,
and the seeds were run on a coarser grid of G; it does not say whether a
stand-in for missing data counts as `assumed`, which was set only where another
reading or definition changes the outcome; the rule for several readings is
said not to apply to claims of absence but does not cover an open method
upstream, such as the simulator, and all readings were run; "filed under the
wrong subject" is an example of critical, but critical also requires that
nothing in the files shows it, and the misfiled data were rated major because
the file names do; the README is part of the run hash, so editing it forces a
full rerun, which the protocol does not warn of; and it has no rule for
changing a method after seeing results, which was disclosed in the record for
the two claims whose outcome changed.
== docs/pilot-notes/agarwal-2018-01.md
# agarwal-2018, Agarwal et al. 2018
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/rockhill-2023/author-report.md; for f in summaries/*.md; do echo "== $f"; cat "$f"; done | tail -n 30
```

**Agent calls Bash**

```bash
for f in $(ls transcripts/rockhill-2023/*-report.md | grep -v author-report); do echo "== $f"; cat $f; done
```

```
The attempt is written and handed over for verification, but `entry.py all` never completed and one of the 35 claims is blocked. Of the other 34, 25 are reproduced, 7 partially reproduced and 2 not reproduced. `entry.py check` gives 0 errors, and nothing is committed or pushed.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means it changes under at least one of the four other seeds.

| Claim | Outcome | Main result |
|---|---|---|
| contacts-analyzed | reproduced | 978 contacts (paper 979) |
| table1-response-times | partial | 7 of 8 means; Subject 11 is 0.875 s, not 0.595 |
| table1-task-accuracy | reproduced | 8 of 8 |
| table1-events-used | reproduced | 8 of 8 within 10% |
| pca-optimal-components | blocked (`too_large`) | notebook did not finish in time |
| pca-variance-explained | reproduced | 60.6% (paper 60.2%) |
| fig3-accuracy-above-null | reproduced | 0.615 against 0.508 |
| fig3-significant-contacts | partial, S | 36.4% (paper 41.5%); other splits 37.4 to 41.8% |
| fig3-accuracy-distribution-unimodal-skewed | reproduced, A | skewness 0.60, one mode |
| fig4-accuracy-by-lobe | reproduced | 0.821, 0.643, 0.590 |
| fig4-temporal-coverage-and-significance | reproduced | 73 of 285 temporal contacts significant |
| fig5-unlabelled-contacts | not reproduced | 41 or 43 (paper 48, lower bound 43.2) |
[... 92 more lines not kept]
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bwipchkyb.txt

Preview (first 2KB):
== transcripts/rockhill-2023/author-revise-1-report.md
The round 1 revision is done, except that one conclusion was corrected after the final clean run. That run (`entry.py all`) passed in 110 min, with every notebook under 60. Reading its output showed that the text for `bipolar-reference-similar-count` still had development numbers, so I fixed the notebook and the record.

**Before round 2:** that prose edit means the run stamp no longer matches the entry. The executed copy of `bipolar_reference.ipynb` still shows the old sentence, though its printed numbers are right. The next `run` will execute everything again, and there was no time left for that here. No code changed, and `entry.py check` gives 0 errors.

## Outcomes
The record now has 24 reproduced, 9 partially reproduced, 2 not reproduced and 0 blocked. Three outcomes changed:

| Claim | Before | Now | Why |
|---|---|---|---|
| `pca-optimal-components` | blocked | not reproduced | The search was run. Accuracy peaks at 65 components, not 50, on a nearly flat curve. |
| `fig8-svm-clusters-agree` | not reproduced | partially reproduced | The PCA solver changed. Three of four other seeds would give not reproduced. |
| `fig11-cue-locked-more-smeared` | reproduced | partially reproduced | The PCA solver changed. The counts are 446 v 446 and 769 v 756. |

The last two follow from using the randomized PCA that M5 in the claims file names, in place of exact components.

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bwipchkyb.txt; head -c 17500 $F | tail -c +1900
```

```
comparison of solver seeds and exact components over all contacts.
- **Electrode positions:** a check against the authors' files, which agree in all 8 patients.
- **Labels:** a count of contacts with more than one gray matter label.
- **Bipolar notebook:** it now uses one linear-algebra thread per process, like the main one.
- **Record:** round 1 is recorded with a response for each of the 35 claims, and there is one new finding, a question on the number of components.
- **Questions file:** `questions/rockhill-2023.yaml` has one question, on `table1-response-times`. No claim was changed.

## Not done
- **Label tie-break on the template brain:** its segmentation is not in the dataset. I bounded the effect instead: 144 of 925 contacts have more than one gray label, and no outcome I checked changes.
- **Full component grid for seeds 1 to 4:** these use every third component number, to save time.
- **Question on O1's 979 - 54:** I did not ask one, as it does not misread the paper or affect an outcome.

Nothing was committed or pushed.
== transcripts/rockhill-2023/author-revise-2-report.md
The round 2 revision is done. No outcome changed: 24 claims are reproduced, 9 partially reproduced and 2 not reproduced. The last clean run passed in 94 minutes, with every notebook under 48.

**Before the next run:** I corrected one conclusion, in `bipolar_reference.ipynb`, after that clean run. The run stamp therefore no longer matches the entry, and the stored executed copy of that notebook still shows the old sentence. I re-executed that notebook on its own and it printed the same numbers as the clean run. There was no time for a third full run. `entry.py check` gives 0 errors.

## The main problem
The verifier was right that some conclusions quoted numbers from a different run. Linear-algebra rounding differs between processors, and that changes single test trials and counts near a threshold. `seeg.py` now fixes this, so results should no longer depend on the processor. I then re-
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3531c6b4-6721-4d6d-8663-574ffeb21356/tool-results/bwipchkyb.txt; tail -c +17400 $F
```

```
code's own draw could therefore have been run.
   - The archive also holds the authors' own search, `derivatives/analysis_data/n_components_dist.npz` (208,596 bytes). Cell 5 lists it, but it is never opened.
   - The stored analysis used 46 components (cell 12). That is within the tolerance of 5 but is not an independent test.

2. **[affects a conclusion] Exact PCA replaces the randomized solver (`seeg._pca`, `seeg.svm`).**
   - M5 specifies the randomized solver, with the protocol's seeds applied to the PCA. The helper states the change, but its effect is checked on one contact only (cell 8). There, accuracy moved between 0.900 and 0.925.
   - fig3-significant-contacts misses its tolerance by about 9 contacts of 925, so solver noise could change the outcome. No all-contact run with the randomized solver is shown.

3. **[affects a conclusion] The trial set decides fig3-significant-contacts (cell 29).**
   - Excluding wrong-key and no-key trials follows the Methods and M2, so the choice is legitimate.
   - Table 1's "Events Used" equals the count of all photodiode-timed trials in all eight patients (cell 23). The linked code does not exclude wrong or missing keys either.
   - On the code's trials the result is 378 of 925 (40.9%), which is within tolerance. Four of the five splits also fall within tolerance. The partial outcome should be reported with this.
   - The claims file's list of inconsistencies does not mention that Table 1 contradicts the stated exclusions.

4. **[affects a conclusion] fig8-svm-clusters-agree sits on a threshold (cell 60).**
   - The third correlation is 0.498 against a limit of 0.5.
   - The pooled null quantile, which the code uses and the Figure 8 legend permits, gives 0.540. The 978 contacts give 0.505. Both are partial.
   - M7 makes the per-point quantile the main one, so I keep not_reproduced. "Almost exact" fails in every reading.

5. **[affects a conclusion] Several outcomes change with the random split (seeds_line outputs).**
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x,p=''):
    if isinstance(x,dict):
        if any('ds004473' in str(v) for v in x.values() if isinstance(v,(str,int))): print(p,json.dumps(x,indent=1)[:3000])
        for k,v in x.items():
            if 'ds004473' in k: print(p,k,json.dumps(v)[:3000])
            w(v,p+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+'/%d'%i)
w(d)
E
cat summaries/README.md; grep -rl ds004473 targets; git status --short; grep -n "CatalystNeuro" docs/pilot-notes/*.md | head -5
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
targets/openneuro.json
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
?? scripts
docs/pilot-notes/alasfour-2024-01.md:63:The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
docs/pilot-notes/alasfour-2024-01.md:64:of CatalystNeuro are listed as contributors). In sub-01_ses-7 and sub-04_ses-3
docs/pilot-notes/amjad-2025-01.md:11:The dandiset was converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb,
docs/pilot-notes/amjad-2025-02.md:38:The dataset was converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb).
docs/pilot-notes/azcorra-2023-01.md:41:The dandiset was converted by CatalystNeuro (catalystneuro/dombeck-lab-to-nwb).
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml
d=json.load(open('targets/openneuro.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds004473' in [str(v) for v in x.values()]: print(json.dumps(x,indent=1)[:3000])
        for k,v in x.items():
            if 'ds004473' in k: print(k,json.dumps(v)[:3000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
a=yaml.safe_load(open('attempts/rockhill-2023-01.yaml'))['outcomes']
for k in ('assumed','seed_sensitive'):
    l=[o['claim'] for o in a if o.get(k)]; print(k,len(l),l)
for s in ('partially_reproduced','not_reproduced'): print(s,[o['claim'] for o in a if o['outcome']==s])
E
git check-ignore docs/pilot-notes summaries; ls docs/pilot-notes | grep rockhill
```

```
{
 "id": "ds004473",
 "name": "sEEG Forced Two-Choice Task",
 "url": "https://openneuro.org/datasets/ds004473/versions/1.0.2",
 "doi": "10.18112/openneuro.ds004473.v1.0.2",
 "published_version": "1.0.2",
 "git_commit": "62c4247bc6f2a858cdf7c325ff5beb0ba3564a61",
 "versions": 3,
 "latest": true,
 "published": "2023-02-09",
 "license": "CC0",
 "bids_version": "1.9.2",
 "modalities": [
  "ieeg",
  "mri"
 ],
 "subjects": 8,
 "sessions": [],
 "tasks": [
  "SlowFast"
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/rockhill-2023-01.md <<'E'
# rockhill-2023, Rockhill et al. 2023

Twenty-four claims reproduced on the dataset, nine partially and two not
reproduced; none is blocked. Ten outcomes rest on an assumption, mostly a
threshold or measure for a comparison the paper makes by eye, and ten are marked
seed sensitive. The first verification round agreed with 34 of the 35 outcomes
and did not accept `too_large` as the reason for blocking
`pca-optimal-components`; the author ran the search, which gave not reproduced.
The second round agreed with 33 and would have rated `pca-optimal-components`
and `fig11-cue-locked-more-smeared` reproduced; the author kept both, as not
reproduced and partially reproduced, with the disagreement recorded, and there
was no third round. It pins version 1.0.2. The paper, "Stereo-EEG recordings
extend known distributions of canonical movement-related oscillations" (J.
Neural Eng., doi:10.1088/1741-2552/acae0a), classifies sEEG spectrograms of
movement against the inter-trial interval, contact by contact, in eight epilepsy
patients who answered arrow cues with a key press, and maps where the beta,
alpha, gamma and delta changes behind the classification lie. The claims were
written from the full text and the authors' code, without the figures. Every
claim could be tested, though the code's choice between several anatomical
labels could not be run, as the template brain is not in the dataset. Mean
accuracy is 0.616 for movement and 0.507 for the null over 925 contacts (p =
3e-142), and it is highest in sensorimotor contacts (0.812, from 12 contacts in
three patients), then frontal (0.644) and temporal ones (0.590). Beta falls
before the keypress, beta and gamma rise after it, delta rises, and
pre-movement alpha rises in about as many contacts as it falls. The share of
significant contacts is 37.2% (344 of 925) against 41.5%, two contacts short of
the tolerance, and 42.3% on the trials the code keeps. The SVM and cluster maps
correlate at 0.829, 0.658 and 0.535, short of the 0.9 assumed for "almost
exact". In the CSP decoding four patients have a beta cell and five an alpha
cell where the paper has five and four, under an assumed threshold of 0.75. The
gamma increase is more frontal than the beta decrease but not less temporal, and
the contacts without a label are 41 or 43 against 48, where the lower bound is
43.2. The component search peaks at 58 components, outside the 45 to 55 allowed,
on a curve within 0.01 of its highest value from 14 to 130, and the cue-locked
map is wider by one of two measures only, close to a tie. In reply to round 1
the PCA was changed from exact components to the randomized solver the claims
file names, which moved `fig8-svm-clusters-agree` from not reproduced to
partially reproduced and `fig11-cue-locked-more-smeared` from reproduced to
partially reproduced. Round 2 found conclusions that quoted numbers from another
execution, because linear-algebra rounding differs between processors; the
kernels were then fixed, everything was run again and no outcome changed. The
author asked a reader no questions at first, and four were added to
`questions/rockhill-2023.yaml` in the two revisions. The first full run was
stopped at a two-hour limit, as the notebooks loaded numpy before its threads
were limited, and the component search was cut off and left out until round 1.
The full run took 110 min after round 1 and 94 min after round 2, and after each
the conclusion of `bipolar_reference.ipynb` was corrected by hand.

In the behavioral table of Subject 1 the column `correct` is 1 when the right
arrow key was pressed and 0 when the left one was, whatever the arrow, so none
of the 137 left trials answered with the right key in time is marked correct
(major); `keypressed` and `left_or_right` show the error. In the other seven
patients late presses count as wrong, which the description does not say. Trials
without a key press have a response time of 0 (1, 12, 8, 7 and 72 trials in
Subjects 2, 5, 9, 10 and 11), and 27 of them have a `Response` event at the
sample of the Go Cue, so averages and epochs include them unless they are
removed (major); trials with a wrong key are not marked in `events.tsv`, and the
last 72 trials of Subject 11 have no key recorded and no reason given. The other
findings on the data are minor. The authors' stored results were made with 46
principal components and hold 978 contacts, where the paper states 50 and 979.
Channels typed SEEG and marked good have no entry in the electrode files (LOFC10
of Subject 1; C127 and C128 of Subjects 5, 9 and 10), and LAH10 of Subject 10, a
bad channel, is listed without coordinates. The reference, the power line
frequency, the manufacturer and the filters are n/a for all eight recordings. In
the paper's code, trials with a wrong key or no key are not excluded, though the
Methods say they were, and the Events Used of Table 1 equal the number of trials
with photodiode timing in all eight patients, 4 to 23 per patient too many by
the Methods' own rule. In the paper, the mean response time of 0.595 s for
Subject 11 is over 225 rows, 72 of them with a response time of 0, where the 153
trials with a key give 0.875 s; Subject 5 has 12 missed trials and 291 events
used of 300; and 979 contacts, 977 degrees of freedom and 924 for the same test
are not explained, where the code leaves out 53 of 978 contacts as
epileptogenic, which the paper does not mention. The questions put to the
paper's authors are by what rule a CSP band was important or a patient not
classified effectively, and which patients are meant for beta and alpha; what
was meant by the comparisons made by eye, and what the numbers were with a
bipolar reference; which trials entered the classification, whether the key was
to be pressed within the cue period and whether the null threshold of the SVM
coefficients was taken per time-frequency point or over all points; and whether
the 50 components come from another run than the stored search, whose maximum is
at 46.

The author's points on the protocol: it wants one seed per claim, but one set of
maps serves about 25 claims, and the seeds were shared and this was stated; the
claims file makes the paper's own split (`random_state=99`) the main one, which
is not a claim seed, and it was used as seed 0 with claim seeds for the other
four; it does not cover authors' stored results in the dataset, which were used
for comparison only; where the Methods and the code differ on the trials, the
Methods were followed and the code's trials run as a variant; a wrong column
that another column contradicts could be critical or major, and major was
chosen; near misses such as 43 against 43.2 and 0.498 against 0.5 have no rule,
and the criteria were applied as written; no block reason means that time ran
out, and `too_large` was used; and `entry.py run` stops any single cell after
3600 s, which the protocol does not mention.
E
cat > summaries/rockhill-2023-01.md <<'E'
Most of the paper's main findings held up in this data: movement could be classified from single sEEG contacts above chance, best in sensorimotor, then frontal, then temporal areas. The expected beta, gamma and delta changes reproduced, as did alpha changes of mixed direction reaching parietal and subcortical areas. Slightly fewer contacts were significant than reported (37.2% against 41.5%), probably because the paper's code kept error and missed trials that its Methods exclude. The near-exact match between classifier and cluster maps, and the patient counts for beta and alpha in the common spatial pattern check, held only in part, as the paper gives no measure or threshold. Gamma increases were more frontal than beta decreases, but not less temporal as reported.
E
wc -w summaries/rockhill-2023-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/rockhill-2023-01.md summaries/rockhill-2023-01.md; awk 'length>80' docs/pilot-notes/rockhill-2023-01.md; grep -c "^- \|^  - claim\|claim:" questions/rockhill-2023.yaml; grep -n "claim" questions/rockhill-2023.yaml; git status --short docs summaries attempts claims entries
```

```
121 summaries/rockhill-2023-01.md
4
1:# Questions from attempt rockhill-2023-01 (author, 2027-01-02) about the claims file
2:# claims/rockhill-2023.yaml, asked under docs/protocol.md, Author, step 1.6, after verification rounds 1 and 2.
7:- claim: table1-response-times
14:    be a reading of its own for this claim?
17:  why: Under the three readings of the criterion seven of eight means match and the claim is partially
20:- claim: contacts-analyzed
31:- claim: table1-events-used
41:- claim: fig9-gamma-more-frontal-less-temporal
?? docs/pilot-notes/rockhill-2023-01.md
?? summaries/rockhill-2023-01.md
```

**Agent**

Both files are drafted. The summary is 121 words, just over the limit, so I'm tightening it.

**Agent calls Bash**

```bash
cat > summaries/rockhill-2023-01.md <<'E'
Most of the paper's main findings held up in this data: movement could be classified from single sEEG contacts above chance, best in sensorimotor, then frontal, then temporal areas. The reported beta, gamma and delta changes reproduced, as did alpha changes of mixed direction reaching parietal and subcortical areas. Slightly fewer contacts were significant than reported (37.2% against 41.5%), probably because the paper's code kept error and missed trials that its Methods exclude. The near-exact match between classifier and cluster maps, and the patient counts for beta and alpha in the common spatial pattern check, held only in part, as the paper gives no measure or threshold. Gamma increases were more frontal than beta decreases, but not less temporal.
E
wc -w summaries/rockhill-2023-01.md; cat docs/pilot-notes/rockhill-2023-01.md | wc; git status --short docs summaries attempts claims entries
```

```
119 summaries/rockhill-2023-01.md
     94    1192    6899
?? docs/pilot-notes/rockhill-2023-01.md
?? summaries/rockhill-2023-01.md
```

**Agent**

# rockhill-2023, Rockhill et al. 2023

Twenty-four claims reproduced on the dataset, nine partially and two not reproduced; none is blocked. Ten outcomes rest on an assumption, mostly a threshold or measure for a comparison the paper makes by eye, and ten are marked seed sensitive. The first verification round agreed with 34 of the 35 outcomes and did not accept `too_large` as the reason for blocking `pca-optimal-components`; the author ran the search, which gave not reproduced. The second round agreed with 33 and would have rated `pca-optimal-components` and `fig11-cue-locked-more-smeared` reproduced; the author kept both, as not reproduced and partially reproduced, with the disagreement recorded, and there was no third round. It pins version 1.0.2. The paper, "Stereo-EEG recordings extend known distributions of canonical movement-related oscillations" (J. Neural Eng., doi:10.1088/1741-2552/acae0a), classifies sEEG spectrograms of movement against the inter-trial interval, contact by contact, in eight epilepsy patients who answered arrow cues with a key press, and maps where the beta, alpha, gamma and delta changes behind the classification lie. The claims were written from the full text and the authors' code, without the figures. Every claim could be tested, though the code's choice between several anatomical labels could not be run, as the template brain is not in the dataset. Mean accuracy is 0.616 for movement and 0.507 for the null over 925 contacts (p = 3e-142), and it is highest in sensorimotor contacts (0.812, from 12 contacts in three patients), then frontal (0.644) and temporal ones (0.590). Beta falls before the keypress, beta and gamma rise after it, delta rises, and pre-movement alpha rises in about as many contacts as it falls. The share of significant contacts is 37.2% (344 of 925) against 41.5%, two contacts short of the tolerance, and 42.3% on the trials the code keeps. The SVM and cluster maps correlate at 0.829, 0.658 and 0.535, short of the 0.9 assumed for "almost exact". In the CSP decoding four patients have a beta cell and five an alpha cell where the paper has five and four, under an assumed threshold of 0.75. The gamma increase is more frontal than the beta decrease but not less temporal, and the contacts without a label are 41 or 43 against 48, where the lower bound is 43.2. The component search peaks at 58 components, outside the 45 to 55 allowed, on a curve within 0.01 of its highest value from 14 to 130, and the cue-locked map is wider by one of two measures only, close to a tie. In reply to round 1 the PCA was changed from exact components to the randomized solver the claims file names, which moved `fig8-svm-clusters-agree` from not reproduced to partially reproduced and `fig11-cue-locked-more-smeared` from reproduced to partially reproduced. Round 2 found conclusions that quoted numbers from another execution, because linear-algebra rounding differs between processors; the kernels were then fixed, everything was run again and no outcome changed. The author asked a reader no questions at first, and four were added to `questions/rockhill-2023.yaml` in the two revisions. The first full run was stopped at a two-hour limit, as the notebooks loaded numpy before its threads were limited, and the component search was cut off and left out until round 1. The full run took 110 min after round 1 and 94 min after round 2, and after each the conclusion of `bipolar_reference.ipynb` was corrected by hand.

In the behavioral table of Subject 1 the column `correct` is 1 when the right arrow key was pressed and 0 when the left one was, whatever the arrow, so none of the 137 left trials answered with the right key in time is marked correct (major); `keypressed` and `left_or_right` show the error. In the other seven patients late presses count as wrong, which the description does not say. Trials without a key press have a response time of 0 (1, 12, 8, 7 and 72 trials in Subjects 2, 5, 9, 10 and 11), and 27 of them have a `Response` event at the sample of the Go Cue, so averages and epochs include them unless they are removed (major); trials with a wrong key are not marked in `events.tsv`, and the last 72 trials of Subject 11 have no key recorded and no reason given. The other findings on the data are minor. The authors' stored results were made with 46 principal components and hold 978 contacts, where the paper states 50 and 979. Channels typed SEEG and marked good have no entry in the electrode files (LOFC10 of Subject 1; C127 and C128 of Subjects 5, 9 and 10), and LAH10 of Subject 10, a bad channel, is listed without coordinates. The reference, the power line frequency, the manufacturer and the filters are n/a for all eight recordings. In the paper's code, trials with a wrong key or no key are not excluded, though the Methods say they were, and the Events Used of Table 1 equal the number of trials with photodiode timing in all eight patients, 4 to 23 per patient too many by the Methods' own rule. In the paper, the mean response time of 0.595 s for Subject 11 is over 225 rows, 72 of them with a response time of 0, where the 153 trials with a key give 0.875 s; Subject 5 has 12 missed trials and 291 events used of 300; and 979 contacts, 977 degrees of freedom and 924 for the same test are not explained, where the code leaves out 53 of 978 contacts as epileptogenic, which the paper does not mention. The questions put to the paper's authors are by what rule a CSP band was important or a patient not classified effectively, and which patients are meant for beta and alpha; what was meant by the comparisons made by eye, and what the numbers were with a bipolar reference; which trials entered the classification, whether the key was to be pressed within the cue period and whether the null threshold of the SVM coefficients was taken per time-frequency point or over all points; and whether the 50 components come from another run than the stored search, whose maximum is at 46.

The author's points on the protocol: it wants one seed per claim, but one set of maps serves about 25 claims, and the seeds were shared and this was stated; the claims file makes the paper's own split (`random_state=99`) the main one, which is not a claim seed, and it was used as seed 0 with claim seeds for the other four; it does not cover authors' stored results in the dataset, which were used for comparison only; where the Methods and the code differ on the trials, the Methods were followed and the code's trials run as a variant; a wrong column that another column contradicts could be critical or major, and major was chosen; near misses such as 43 against 43.2 and 0.498 against 0.5 have no rule, and the criteria were applied as written; no block reason means that time ran out, and `too_large` was used; and `entry.py run` stops any single cell after 3600 s, which the protocol does not mention.

---

Most of the paper's main findings held up in this data: movement could be classified from single sEEG contacts above chance, best in sensorimotor, then frontal, then temporal areas. The reported beta, gamma and delta changes reproduced, as did alpha changes of mixed direction reaching parietal and subcortical areas. Slightly fewer contacts were significant than reported (37.2% against 41.5%), probably because the paper's code kept error and missed trials that its Methods exclude. The near-exact match between classifier and cluster maps, and the patient counts for beta and alpha in the common spatial pattern check, held only in part, as the paper gives no measure or threshold. Gamma increases were more frontal than beta decreases, but not less temporal.

---

Note, not part of either file: `targets/dandisets.json` has no entry for ds004473. Its entry is in `targets/openneuro.json`, and the part of it I saw had no `catalystneuro` field, so the notes do not carry the CatalystNeuro conversion sentence.

## End of run

14 turns, 1 minutes, $1.18 at API prices, result: success.
